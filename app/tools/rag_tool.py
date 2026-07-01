from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.tools import StructuredTool
from app.config import settings

COLLECTIONS = {
    "community_rules": "Use for questions about noise policy, visitor rules, parties/events, garbage disposal, home-based business rules, and general community conduct.",
    "pet_policy": "Use for questions about whether pets are allowed, allowed/restricted breeds, pet deposits, and pet-related restrictions.",
    "amenities_info": "Use for questions about gym, swimming pool, parking, clubhouse, security, amenity timings, booking rules, and booking deposits.",
    "leasing_faq": "Use for general leasing FAQs, lease terms, application process, and leasing policy questions not covered by structured pricing data.",
    "maintenance_policy": "Use for what maintenance charges cover, how to raise a maintenance request, and maintenance SLA (turnaround time) questions.",
}

def _make_retriever_tool(collection_name: str, description: str):
    embeddings = OpenAIEmbeddings(
        model=settings.EMBEDDING_MODEL,
        api_key=settings.OPENAI_API_KEY,
    )

    vectorstore = Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=settings.CHROMA_DIR,
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    def _run(query: str) -> str:
        docs = retriever.invoke(query)
        if not docs:
            return "No relevant policy information found."
        return "\n\n---\n\n".join(d.page_content for d in docs)

    return StructuredTool.from_function(
        func=_run,
        name=f"search_{collection_name}",
        description=description,
    )

def get_rag_tools():
    """
    Returns one Tool per ChromaDB collection. The agent picks the right
    one based on the tool description — this is 'tool routing' for RAG.
    """
    return [
        _make_retriever_tool(name, desc)
        for name, desc in COLLECTIONS.items()
    ]