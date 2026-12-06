#!/usr/bin/env python3
"""(Re)build company.db from company_db_setup.sql. Run any time to reset the data."""
import sqlite3, os
here = os.path.dirname(os.path.abspath(__file__))
db = os.path.join(here, "company.db")
if os.path.exists(db): os.remove(db)
c = sqlite3.connect(db); c.executescript(open(os.path.join(here, "company_db_setup.sql")).read()); c.commit()
print("company.db is ready: employee, branch, client, works_with, branch_supplier")
big = os.path.join(here, "company_big.db")
if os.path.exists(big): os.remove(big)
c = sqlite3.connect(big); c.executescript(open(os.path.join(here, "company_big_setup.sql")).read()); c.commit()
print("company_big.db is ready: same 5 tables, 1,200+ employees, 2,500+ clients, 8,000+ sales")
