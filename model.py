from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings



llm_model = ChatOllama(
    model="llama3.1:8b",
    temperature=0,
    base_url="http://localhost:11436",
)


embed_model = OllamaEmbeddings(
    model="nomic-embed-text:latest",
    base_url="http://localhost:11436",
)





