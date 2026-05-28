from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
import os

DOCS_PATH = "./data/docs"
CHROMA_PATH = "./chroma_db"

def limpar_texto(texto: str) -> str:
    return texto.encode("utf-8", errors="ignore").decode("utf-8")

def ingest():
    documentos = []

    for arquivo in os.listdir(DOCS_PATH):
        if arquivo.endswith(".pdf"):
            caminho = os.path.join(DOCS_PATH, arquivo)
            print(f"Carregando: {arquivo}")
            loader = PyPDFLoader(caminho)
            documentos.extend(loader.load())

    if not documentos:
        print("Nenhum PDF encontrado em data/docs/")
        return

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(documentos)

    for chunk in chunks:
        chunk.page_content = limpar_texto(chunk.page_content)

    print(f"Total de chunks gerados: {len(chunks)}")

    embeddings = OllamaEmbeddings(model="qwen2.5:7b")
    Chroma.from_documents(chunks, embeddings, persist_directory=CHROMA_PATH)
    print("Indexação concluída!")

if __name__ == "__main__":
    ingest()