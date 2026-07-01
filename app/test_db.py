# test_db.py (delete after testing)
from app.db import get_sql_database

db = get_sql_database()
print(db.get_table_info())
print(db.run("SELECT COUNT(*) FROM apartments;"))