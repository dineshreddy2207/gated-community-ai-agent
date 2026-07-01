import os
from dotenv import load_dotenv

load_dotenv()

class Setting:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")

    MYSQL_USER = os.getenv("DB_USER")
    MYSQL_PASSWORD = os.getenv("DB_PASSWORD")
    MYSQL_HOST = os.getenv("DB_HOST")
    MYSQL_NAME = os.getenv("DB_NAME")

    @property
    def MYSQL_URI(self):
        return (
            f"mysql+pymysql://{self.MYSQL_USER}:"
            f"{self.MYSQL_PASSWORD}@{self.MYSQL_HOST}/"
            f"{self.MYSQL_NAME}"
        )

    CHROMA_DIR: str = "chroma_db"
    LLM_MODEL: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"

settings = Setting()