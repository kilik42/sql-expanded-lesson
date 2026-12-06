#!/usr/bin/env python3
"""Case File 102 mission checker.
  python3 check.py 1.1            check missions/1.1.sql
  python3 check.py 1.1 --starter  show starter code (template with ___ blanks)
  python3 check.py all            check every mission and show progress
  Missions X1-X12 use the BIG database (company_big.db): 1,200+ employees, 2,500+ clients, 8,000+ sales
"""
import json, sqlite3, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, ".missions.json")))
M = {m["id"]: m for m in D["missions"]}
G, Y, R, B, X = "\033[92m", "\033[93m", "\033[91m", "\033[1m", "\033[0m"

_BIG = None
def fresh(db=None):
    global _BIG
    c = sqlite3.connect(":memory:")
    if db == "big":
        if _BIG is None: _BIG = open(os.path.join(HERE, "company_big_setup.sql")).read()
        c.executescript(_BIG)
    else:
        c.executescript(D["setup"])
    return c

def student_sql(mid):
    path = os.path.join(HERE, "missions", f"{mid}.sql")
    txt = open(path).read()
    lines = [l for l in txt.splitlines() if not l.strip().startswith("--")]
    return "\n".join(lines).strip()

def norm(v):
    if v is None: return "NULL"
    if isinstance(v, float): return str(round(v, 2)).rstrip("0").rstrip(".") if "." in str(round(v, 2)) else str(round(v, 2))
    if isinstance(v, int): return str(v)
    return str(v).strip()

def friendly(msg):
    rules = [(r"no such table: (\w+)", "There is no table called '{0}'. Tables: employee, branch, client, works_with, branch_supplier."),
             (r"no such column: ([\w.]+)", "There is no column called '{0}'. Check the spelling (type .schema in sqlite3)."),
             (r"incomplete input", "Your code ends too early. Missing a ) or a closing quote '?"),
             (r'near "(.+?)": syntax error', "SQL got confused near '{0}'. Check spelling, commas, quotes, and clause order."),
             (r"(\d+) values for (\d+) columns", "You gave {0} values but the table has {1} columns.")]
    for pat, out in rules:
        m = re.search(pat, msg, re.I)
        if m: return out.format(*m.groups())
    return msg

def show(cols, rows, limit=12):
    w = [max(len(str(c)), *(len(norm(r[i])) for r in rows)) if rows else len(c) for i, c in enumerate(cols)]
    print("  " + " | ".join(str(c).ljust(w[i]) for i, c in enumerate(cols)))
    print("  " + "-+-".join("-" * x for x in w))
    for r in rows[:limit]: print("  " + " | ".join(norm(v).ljust(w[i]) for i, v in enumerate(r)))
    if len(rows) > limit: print(f"  ... ({len(rows)} rows)")

def check(mid, quiet=False):
    m = M[mid]; sql = student_sql(mid)
    if not sql:
        if not quiet: print(f"{Y}Mission {mid}: no SQL yet. Open missions/{mid}.sql and write your query under the line.{X}")
        return False
    c = fresh(m.get("db"))
    try:
        cur = None
        for stmt in [s for s in sqlite3_split(sql)]:
            cur = c.execute(stmt)
        c.commit()
    except sqlite3.Error as e:
        if not quiet: print(f"{R}SQL error:{X} {friendly(str(e))}")
        return False
    if m["type"] == "state":
        ok = c.execute(m["check"]).fetchone()[0] == m["expect"]
        if not quiet: print(f"{G}✓ Mission {mid} cleared! The data changed exactly right.{X}" if ok else f"{Y}Not yet: your code ran, but the data isn't right yet.{X}")
        return ok
    if cur is None or cur.description is None:
        if not quiet: print(f"{Y}Your code ran but didn't return a table. This mission needs a SELECT.{X}")
        return False
    cols = [d[0] for d in cur.description]; rows = cur.fetchall()
    if not quiet: print(f"{B}Your result ({len(rows)} row{'s' if len(rows) != 1 else ''}):{X}"); show(cols, rows)
    exp = m["expected"]; ec = len(m["expected_cols"])
    A = [tuple(norm(v) for v in r) for r in rows]; E = [tuple(norm(v) for v in r) for r in exp]
    msg = None
    if len(cols) != ec: msg = f"Your result has {len(cols)} column(s). This mission wants {ec}. Check what comes after SELECT."
    elif len(rows) != len(exp): msg = f"You got {len(rows)} row(s), but the answer has {len(exp)}. Check your WHERE, JOIN, or LIMIT."
    elif sorted(A) != sorted(E): msg = "Right number of rows, but some values are different. Look closely at your filter."
    elif m["ordered"] and A != E: msg = "Right rows, wrong order. Check ORDER BY (ASC = small→big, DESC = big→small)."
    if not quiet: print(f"{G}✓ Mission {mid} cleared!{X}" if not msg else f"{Y}Not yet: {msg}{X}")
    return msg is None

def sqlite3_split(sql):
    out, buf = [], ""
    for line in sql.splitlines(True):
        buf += line
        if sqlite3.complete_statement(buf): out.append(buf.strip()); buf = ""
    if buf.strip(): out.append(buf.strip())
    return out

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == "all":
        done = 0
        for mid in M:
            ok = check(mid, quiet=True); done += ok
            print(f"  {G+'✓'+X if ok else '·'} {mid:4} {M[mid]['title_en']}")
        print(f"\n{B}{done} / {len(M)} missions cleared{X}")
    elif a[0] in M:
        if "--starter" in a:
            print(f"{B}Starter code for {a[0]}{X} (copy into missions/{a[0]}.sql and fill in each ___):\n"); print(M[a[0]]["frame"])
        elif "--answer" in a:
            print("Ask your teacher for the answer key. 😉")
        else:
            check(a[0])
    else:
        print(f"Unknown mission '{a[0]}'. Try: python3 check.py all")
