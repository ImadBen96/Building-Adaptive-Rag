from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from model import embed_model


#get the file content
file_path = "data/physique_doc.pdf"
loader = PyPDFLoader(file_path)

docs = loader.load()

docs_list = [item for sublist in docs for item in sublist ]

text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
    chunk_size=500,chunk_overlap=0
)
doc_splits = text_splitter.split_documents(docs)

### create vector store with documents
vectoreStore = Chroma.from_documents(
    documents=doc_splits,
    collection_name="physics-rag",
    embedding=embed_model,
    persist_directory="./.chroma"
)

### create retriver
# results = vectoreStore.similarity_search(
#     'donne moi la définition de la condensateur ?',
#     k=3
# )
#
# print(results)

retriever = vectoreStore.as_retriever()

# res = retriever.invoke("donne moi la définition de la condensateur ?")
#
# print(res)