# 🕵️ Case File 102 · SQL Mission Lab

A company keeps everything in a database. Your job: ask it questions with SQL and find out **who employee 102 really is**.

There are **two ways** to play. Your teacher will tell you which one.

---

## Option A: The Mission Lab (browser)

When the Codespace finishes loading, the **SQL Mission Lab** opens in a panel automatically.

If it doesn't:
1. Click the **PORTS** tab at the bottom of the screen.
2. Find **8000 · SQL Mission Lab**.
3. Click the 🌐 globe icon to open it in a new tab.

Still nothing? In the terminal, run:
```bash
python3 -m http.server 8000 --directory lab
```

---

## Option B: Real SQL in the terminal

### 1. Explore the database
```bash
sqlite3 company.db
```
Then try:
```sql
.tables
.schema employee
SELECT * FROM employee;
.quit
```

### 2. Do the missions
1. Open the `missions` folder and click **`1.1.sql`**.
2. Read the comments at the top. Write your SQL **under the line**.
3. Save (**Ctrl + S**), then check it in the terminal:
```bash
python3 check.py 1.1
```
4. Green ✓ means correct. Move on to `1.2.sql`.

| Command | What it does |
|---|---|
| `python3 check.py 1.1` | Checks mission 1.1 |
| `python3 check.py 1.1 --starter` | Shows a template with `___` blanks to fill in |
| `python3 check.py all` | Shows your progress on every mission |
| `python3 setup_db.py` | Resets `company.db` if you changed the data |

💡 You can't break anything. The checker always runs your code on a fresh copy of the database.

---

## The tables

| Table | What's in it | Key columns |
|---|---|---|
| `employee` | 9 employees | **emp_id** (PK), super_id → employee, branch_id → branch |
| `branch` | 4 branches | **branch_id** (PK), mgr_id → employee |
| `client` | 7 clients | **client_id** (PK), branch_id → branch |
| `works_with` | who sold to whom | **emp_id + client_id** (PK), total_sales |
| `branch_supplier` | suppliers | **branch_id + supplier_name** (PK), supply_type |

## Cheat sheet
```sql
SELECT columns FROM table WHERE condition ORDER BY column DESC LIMIT 3;
-- order: SELECT → FROM → JOIN … ON → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT
-- text and dates in single quotes: 'F', '1970-01-01'
```

---

## 🔥 BIG DATA MODE: `company_big.db`

Same 5 tables, same columns, **way more data**:

| Table | Rows |
|---|---|
| `employee` | 1,209 |
| `branch` | 30 |
| `client` | 2,507 |
| `works_with` | 8,211 |
| `branch_supplier` | 98 |

The original company (David, Michael, Jim, Scranton, Stamford…) is still inside, but now it's one small part of a much bigger company.

```bash
sqlite3 company_big.db
```
```sql
SELECT COUNT(*) FROM employee;
SELECT * FROM employee LIMIT 10;   -- always LIMIT when exploring big tables!
```

### Big Data missions: X1 to X12
Open `missions/X1.sql` … `missions/X12.sql`, then check with `python3 check.py X1`.

Missions X9 to X12 are an **investigation**: something in this data doesn't add up. Follow the evidence.

> 💡 Tip: with thousands of rows, never run `SELECT *` without `LIMIT`. Count first, then look.
