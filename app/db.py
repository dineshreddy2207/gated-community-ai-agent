from langchain_community.utilities import SQLDatabase
from app.config import settings

def get_sql_database() -> SQLDatabase:
    """
    Connects LangChain's SQLDatabase wrapper to your existing MySQL DB.
    include_tables restricts the agent to ONLY these tables — this matters
    because LangChain's SQL agent reads table schemas into the prompt, and
    you don't want it wandering into unrelated tables or running risky queries.
    """

    db = SQLDatabase.from_uri(settings.MYSQL_URI,include_tables=["apartments", "pricing", "amenities"],sample_rows_in_table_info=2)
    return db