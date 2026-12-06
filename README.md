<p align="center">
  <img src="assets/banner.svg" alt="Case File 102: SQL Mission Lab" width="100%">
</p>

<p align="center">
  <img src="assets/badge-sql.svg" alt="Language: SQL">
  <img src="assets/badge-engine.svg" alt="Engine: SQLite 3">
  <img src="assets/badge-missions.svg" alt="Missions: 35">
  <img src="assets/badge-checker.svg" alt="Feedback: automated">
  <img src="assets/badge-lang.svg" alt="Languages: English and Spanish">
  <img src="assets/badge-env.svg" alt="Runs in Codespaces and the browser">
</p>

<p align="center">
  A structured introduction to SQL built around a realistic relational database.<br>
  Students write real queries, receive immediate feedback, and progress from basic retrieval to multi-table analysis.
</p>

---

## Contents

1. [Overview](#overview)
2. [Quick Start](#quick-start)
3. [Repository Structure](#repository-structure)
4. [The Database](#the-database)
5. [Missions](#missions)
6. [Expanded Dataset](#expanded-dataset)
7. [Checker Reference](#checker-reference)
8. [SQL Reference](#sql-reference)
9. [Troubleshooting](#troubleshooting)
10. [For Teachers](#for-teachers)

---

## Overview

This repository contains a self-contained SQL learning environment based on a fictional paper company. The company's records are stored across five related tables, and students answer a sequence of questions about that data using SQL.

| Detail | Description |
|:--|:--|
| **Audience** | High school students with no prior SQL experience |
| **Time** | One to two 90-minute class periods; the expanded dataset extends further |
| **Skills** | `SELECT`, filtering, sorting, aggregation, grouping, joins, nested queries, data modification |
| **Environment** | GitHub Codespaces (terminal and browser) or any modern web browser |
| **Feedback** | Every mission is checked automatically, with specific guidance when a result is incorrect |

The work culminates in **Case File 102**: identifying an employee, the branch they manage, and their sales record using only SQL.

---

## Quick Start

The Codespace configures itself on first launch. It installs SQLite, builds both databases, opens this README, and starts the Mission Lab. Initial setup takes one to two minutes.

There are two ways to work. Use the one your teacher assigns.

### Option A: Mission Lab (browser)

The Mission Lab opens automatically in a panel. If it does not:

1. Open the **Ports** tab in the bottom panel.
2. Locate port **8000 (SQL Mission Lab)**.
3. Select the globe icon to open it.

To start the server manually:

```bash
python3 -m http.server 8000 --directory lab
```

### Option B: Terminal

Explore the database interactively:

```bash
sqlite3 company.db
```

```sql
.tables
.schema employee
SELECT * FROM employee;
.quit
```

Complete a mission:

1. Open `missions/1.1.sql` and read the brief at the top of the file.
2. Write your query below the final comment line.
3. Save the file (**Ctrl + S**).
4. Run the checker:

```bash
python3 check.py 1.1
```

---

## Repository Structure

```text
sql-case-file-102/
├── .devcontainer/
│   └── devcontainer.json      Codespace configuration
├── assets/                    Images used in this README
├── lab/
│   └── index.html             Browser-based Mission Lab
├── missions/                  One .sql file per mission (1.1 – 5.4, B.1 – B.3, X1 – X12)
├── check.py                   Automated mission checker
├── setup_db.py                Builds company.db and company_big.db
├── company_db_setup.sql       Schema and data for the standard database
├── company_big_setup.sql      Schema and data for the expanded database
└── README.md
```

---

## The Database

<p align="center">
  <img src="assets/schema.svg" alt="Entity relationship diagram of the company database" width="100%">
</p>

| Table | Contents | Primary key | Foreign keys |
|:--|:--|:--|:--|
| `employee` | Employees and their salaries | `emp_id` | `super_id` → `employee`, `branch_id` → `branch` |
| `branch` | Office locations | `branch_id` | `mgr_id` → `employee` |
| `client` | Customers | `client_id` | `branch_id` → `branch` |
| `works_with` | Sales between employees and clients | `emp_id`, `client_id` | `emp_id` → `employee`, `client_id` → `client` |
| `branch_supplier` | Suppliers used by each branch | `branch_id`, `supplier_name` | `branch_id` → `branch` |

**Example relationship:** employee 102 has `branch_id = 2`. In the `branch` table, branch 2 is Scranton, and its `mgr_id` refers back to employee 102.

---

## Missions

Missions are grouped into levels that build on one another. Each level introduces a small set of SQL concepts.

| Level | Missions | Concepts | Database |
|:--:|:--|:--|:--|
| 1 | `1.1` – `1.4` | `SELECT`, `ORDER BY`, `LIMIT` | `company.db` |
| 2 | `2.1` – `2.5` | `WHERE`, `AND`, `BETWEEN`, `LIKE` | `company.db` |
| 3 | `3.1` – `3.4` | `COUNT`, `AVG`, `SUM`, `GROUP BY` | `company.db` |
| 4 | `4.1` – `4.3` | `JOIN`, `LEFT JOIN` | `company.db` |
| 5 | `5.1` – `5.4` | Nested queries, `IN`, `HAVING` | `company.db` |
| 6 | `B.1` – `B.3` | `INSERT`, `UPDATE`, `DELETE` | `company.db` |
| X | `X1` – `X12` | Analysis at scale, multi-table joins, self-joins | `company_big.db` |

Each mission file contains the task in English and Spanish, a hint, and the command used to check it.

---

## Expanded Dataset

`company_big.db` uses the same schema with substantially more data. The original records are preserved within it.

| Table | Standard | Expanded |
|:--|--:|--:|
| `employee` | 9 | 1,209 |
| `branch` | 4 | 30 |
| `client` | 7 | 2,507 |
| `works_with` | 9 | 8,211 |
| `branch_supplier` | 7 | 98 |

```bash
sqlite3 company_big.db
```

```sql
SELECT COUNT(*) FROM employee;
SELECT * FROM employee LIMIT 10;
```

Missions **X1 – X8** focus on analysis that only becomes meaningful at scale. Missions **X9 – X12** form an investigation into an irregularity in the sales data.

> **Note:** When working with large tables, use `LIMIT` while exploring and `COUNT(*)` to check the size of a result before displaying it.

---

## Checker Reference

| Command | Description |
|:--|:--|
| `python3 check.py <mission>` | Check a single mission, for example `python3 check.py 2.3` |
| `python3 check.py <mission> --starter` | Display a starter template with blanks to complete |
| `python3 check.py all` | Display progress across all missions |
| `python3 setup_db.py` | Rebuild both databases from their setup scripts |

The checker runs each query against a fresh copy of the database, so mission work never alters the original data. When a result is incorrect, the checker reports whether the column count, row count, values, or order differ from the expected result.

---

## SQL Reference

**Clause order**

```sql
SELECT   columns
FROM     table
JOIN     other_table ON table.key = other_table.key
WHERE    condition
GROUP BY column
HAVING   condition
ORDER BY column [ASC | DESC]
LIMIT    number;
```

**Conventions**

| Rule | Example |
|:--|:--|
| Text and dates are enclosed in single quotes | `'F'`, `'1970-01-01'` |
| Numbers are written without quotes or separators | `250000` |
| Columns are separated by commas, with none after the last | `first_name, salary` |
| Table and column names must match exactly | `employee`, `birth_day` |
| Statements end with a semicolon | `;` |

---

## Troubleshooting

| Message | Likely cause | Resolution |
|:--|:--|:--|
| `no such table` | Misspelled table name | Table names are singular, for example `employee` |
| `no such column` | Misspelled column name | Compare against the schema above, for example `birth_day` |
| `syntax error` | Clause order or punctuation | Check clause order and commas before `FROM` |
| `incomplete input` | Unclosed parenthesis or quote | Add the missing `)` or `'` |
| Zero rows returned | Text value does not match | Check spelling and capitalization inside quotes |
| `UNIQUE constraint failed` | Duplicate primary key | Use an ID that does not already exist |
| Mission Lab does not load | Server not running | Run `python3 -m http.server 8000 --directory lab` |
| `sqlite3: command not found` | Setup did not complete | Run `sudo apt-get install -y sqlite3`, then `python3 setup_db.py` |

<details>
<summary><b>Glossary (English · Español)</b></summary>
<br>

| Term | Español | Definition |
|:--|:--|:--|
| Database | Base de datos | An organized collection of related information |
| Table | Tabla | A set of records with the same columns |
| Row (record) | Fila (registro) | A single entry in a table |
| Column (attribute) | Columna (atributo) | A single property recorded for every row |
| Primary key | Llave primaria | A column, or set of columns, that uniquely identifies each row |
| Foreign key | Llave foránea | A column that references a primary key in another table |
| Query | Consulta | A request for data written in SQL |
| NULL | Nulo | The absence of a value |

</details>

---

## For Teachers

**Distributing the repository**

1. Push this repository to GitHub.
2. In **Settings**, enable **Template repository**.
3. Share the repository link. Students select **Use this template**, or **Code → Codespaces → Create codespace**.

**Suggested sequence**

| Segment | Duration | Activity |
|:--|:--|:--|
| Introduction | 5 min | Introduce the scenario and the database diagram |
| Guided video | 25–30 min | Students complete the guided viewing worksheet |
| Missions | 45–60 min | Levels 1 – 3, followed by Levels 4 – 6 |
| Extension | Ongoing | Expanded dataset, Missions X1 – X12 |

**Notes**

- Students who start from an uploaded copy rather than a template must run `python3 setup_db.py` once.
- Answers are not stored in plain text in this repository. Expected results are stored for checking purposes only.
- The browser Mission Lab includes a printable progress report for each student.

---

<p align="center"><sub>Case File 102 · SQL Mission Lab</sub></p>
