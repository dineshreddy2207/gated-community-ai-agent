from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_openai import ChatOpenAI, OpenAI
from app.db import get_sql_database
from app.config import settings

def get_sql_tools():
    """
    Returns a list of LangChain Tools for SQL interaction:
    - sql_db_list_tables
    - sql_db_schema
    - sql_db_query
    - sql_db_query_checker

    The agent decides which of these to call and in what order —
    e.g. it'll usually check schema before writing a query.
    """
    db = get_sql_database()
    llm = ChatOpenAI(model=settings.LLM_MODEL, temperature=0, api_key=settings.OPENAI_API_KEY)

    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    return toolkit.get_tools()


