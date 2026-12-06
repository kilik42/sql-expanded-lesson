#!/usr/bin/env python3
"""Generate company_big_setup.sql: same schema as the Company Database, much more data.
The original rows (employees 100-108, branches 1-4, clients 400-406, their sales and suppliers) are kept exactly."""
import random, json, os, sqlite3
R = random.Random(102)
HERE = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(HERE, ".missions.json")))["setup"]

FIRST_F = "Aaliyah Abigail Adriana Aisha Alejandra Alexis Amara Ana Angela Ariana Ava Bianca Brianna Camila Carmen Chloe Daniela Destiny Diana Elena Emily Emma Esperanza Fatima Gabriela Grace Hana Imani Isabella Jada Jasmine Jessica Jordan Julia Kayla Keisha Kiara Lauren Layla Leah Lucia Madison Maria Maya Mei Mia Monica Nadia Naomi Nia Olivia Paola Priya Rosa Sara Sofia Tanya Valeria Vanessa Ximena Yasmin Zoe".split()
FIRST_M = "Aaron Adrian Ahmed Alejandro Andre Angel Anthony Brandon Caleb Carlos Christian Daniel Darius David Diego Dmitri Elijah Emmanuel Eric Ethan Gabriel Hector Ibrahim Isaac Jamal Jason Javier Jayden Jesus Jonathan Jose Juan Julian Kevin Kwame Liam Luis Malik Marcus Mateo Miguel Mohammed Nathan Noah Omar Oscar Rafael Ricardo Ryan Samuel Santiago Terrence Tyler Victor Wei Xavier Yusuf Zion".split()
LAST = "Adams Ahmed Alvarez Anderson Baker Banks Bell Brooks Brown Bryant Campbell Carter Castillo Chen Clark Collins Cruz Davis Diaz Edwards Evans Flores Ford Garcia Gomez Gonzalez Gray Green Gupta Hall Harris Hernandez Hill Howard Hughes Jackson James Jenkins Johnson Jones Kim Kowalski Lee Lewis Lopez Martin Martinez Mendoza Miller Mitchell Moore Morales Morgan Murphy Nguyen Nowak Okafor Ortiz Patel Perez Phillips Price Ramirez Reed Reyes Rivera Roberts Robinson Rodriguez Rogers Ross Russell Sanchez Scott Shah Singh Smith Stewart Sullivan Taylor Thomas Thompson Torres Turner Walker Ward Washington Watson White Williams Wilson Wright Young Zhang".split()
CITIES = "Chicago Nashua Utica Akron Albany Syracuse Toledo Dayton Erie Allentown Hartford Rochester Pittsburgh Lansing Peoria Rockford Gary Madison Milwaukee Duluth Omaha Tulsa Wichita Fresno Tucson Boise".split()
BIZ_A = "Lakeside Midwest Summit Riverbend Northstar Harbor Capital Golden Pioneer Evergreen Keystone Liberty Union Prairie Granite Maple Cedar Bluewater Redline Silverline Metro Crossroads Heritage Sunrise Iron".split()
BIZ_B = "Dental Logistics Printing Law Auto Bakery Fitness Realty Insurance Pharmacy Construction Clinic Academy Studios Hardware Florists Plumbing Catering Media Labs Freight Pediatrics Brewing Outfitters Accounting".split()
BIZ_C = "Group, LLC, Co., Inc., Partners, Services, & Sons, Associates, Corp.".split(", ")
SUPPLIERS = [("Hammer Mill", "Paper"), ("Uni-ball", "Writing Utensils"), ("Patriot Paper", "Paper"), ("J.T. Forms & Labels", "Custom Forms"),
             ("Stamford Labels", "Custom Forms"), ("Staple Kings", "Office Supplies"), ("InkWorks", "Printer Ink"), ("ClearView Envelopes", "Envelopes"),
             ("Great Lakes Paper", "Paper"), ("Precision Pens", "Writing Utensils"), ("BoxCo", "Shipping Boxes"), ("Brightline Toner", "Printer Ink")]
q = lambda s: "'" + s.replace("'", "''") + "'"

out = [base, "\n-- ===== expanded data (generated, seed 102) =====\n"]
emp, branches, clients, sales = [], [], [], {}
next_emp = 109
# new branches 5..30, each with a manager
for i, city in enumerate(CITIES[:26]):
    bid = 5 + i
    sex = R.choice("MF"); fn = R.choice(FIRST_F if sex == "F" else FIRST_M); ln = R.choice(LAST)
    mid = next_emp; next_emp += 1
    by = R.randint(1960, 1985)
    emp.append([mid, fn, ln, f"{by}-{R.randint(1,12):02d}-{R.randint(1,28):02d}", sex, R.randrange(72000, 125000, 500), 100, bid])
    branches.append((bid, city, mid, f"{R.randint(1995, 2025)}-{R.randint(1,12):02d}-{R.randint(1,28):02d}"))
# staff: spread across branches 2..30 (Buffalo 4 gets a few, still no manager)
staff_branches = [2, 3, 4] + [b[0] for b in branches]
mgr_of = {2: 102, 3: 106, 4: 100, **{b[0]: b[2] for b in branches}}
while next_emp < 1309:
    bid = R.choice(staff_branches); sex = R.choice("MF")
    by = R.choices([R.randint(1958, 1979), R.randint(1980, 1999), R.randint(2000, 2004)], [3, 5, 1])[0]
    emp.append([next_emp, R.choice(FIRST_F if sex == "F" else FIRST_M), R.choice(LAST), f"{by}-{R.randint(1,12):02d}-{R.randint(1,28):02d}",
                sex, R.randrange(38000, 82000, 500), mgr_of[bid], bid])
    next_emp += 1
# planted: 3 employees who earn more than their manager
for e in R.sample([e for e in emp if e[6] not in (100,)], 3): e[5] = 135000
# clients 407..2906
names = set(["Dunmore Highschool", "Lackawana Country", "FedEx", "John Daly Law, LLC", "Scranton Whitepages", "Times Newspaper"])
cid = 407
while cid < 2907:
    n = f"{R.choice(BIZ_A)} {R.choice(BIZ_B)} {R.choice(BIZ_C)}"
    if n in names: continue
    names.add(n); clients.append((cid, n, R.choice(staff_branches[:1] + staff_branches[1:]))); cid += 1
by_branch_emp = {}
for e in emp: by_branch_emp.setdefault(e[7], []).append(e[0])
by_branch_emp.setdefault(2, []).extend([102, 103, 104, 105]); by_branch_emp.setdefault(3, []).extend([106, 107, 108])
# sales: mostly to clients in the same branch
for (c_id, _, bid) in clients:
    pool = by_branch_emp.get(bid) or by_branch_emp[2]
    for _ in range(R.choices([0, 1, 2, 3, 4, 5, 6, 8], [6, 14, 18, 18, 16, 12, 9, 7])[0]):
        e_id = R.choice(pool)
        if (e_id, c_id) in sales: continue
        amt = int(round(R.lognormvariate(10.0, 0.9) / 50) * 50); sales[(e_id, c_id)] = max(500, min(amt, 400000))
# planted anomaly: one gigantic cross-branch sale
far_client = next(c for c in clients if c[2] == 30)
sus = next(e for e in emp if e[7] == 7 and e[0] != mgr_of[7])
sales[(sus[0], far_client[0])] = 4750000
# branch suppliers for new branches
bsup = []
for (bid, *_r) in branches:
    for s, t in R.sample(SUPPLIERS, R.randint(2, 5)): bsup.append((bid, s, t))

for e in emp: out.append(f"INSERT INTO employee VALUES({e[0]},{q(e[1])},{q(e[2])},{q(e[3])},{q(e[4])},{e[5]},{e[6]},{e[7]});")
for b in branches: out.append(f"INSERT INTO branch VALUES({b[0]},{q(b[1])},{b[2]},{q(b[3])});")
for c in clients: out.append(f"INSERT INTO client VALUES({c[0]},{q(c[1])},{c[2]});")
for (e_id, c_id), amt in sales.items(): out.append(f"INSERT INTO works_with VALUES({e_id},{c_id},{amt});")
for b in bsup: out.append(f"INSERT INTO branch_supplier VALUES({b[0]},{q(b[1])},{q(b[2])});")
sql = "-- Company Database: EXPANDED (same 5 tables, much more data)\nPRAGMA foreign_keys = OFF;\nBEGIN;\n" + "\n".join(out) + "\nCOMMIT;\n"
open(os.path.join(HERE, "company_big_setup.sql"), "w").write(sql)
c = sqlite3.connect(":memory:"); c.executescript(sql)
for t in ["employee", "branch", "client", "works_with", "branch_supplier"]: print(t, c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
print("suspicious emp", sus[0], sus[1], sus[2], "client", far_client)
