from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

CHROMA_PATH = "./chroma_db"

PROMPT_TEMPLATE = """
You are an expert assistant in Machine Learning applied to astronomy.
Use the context below to answer the question.
Always respond in the same language as the question.
If the answer is not in the context, use your general knowledge but mention it.

Context: {context}

Question: {question}

Answer:"""

def get_chain():
    embeddings = OllamaEmbeddings(model="qwen2.5:7b")

    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    llm = OllamaLLM(model="qwen2.5:7b")

    prompt = PromptTemplate.from_template(PROMPT_TEMPLATE)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain