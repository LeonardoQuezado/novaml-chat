from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

CHROMA_PATH = "./chroma_db"

PROMPT_TEMPLATE = """You are an expert assistant in Machine Learning applied to astronomy.
Use the scientific context below to answer the question.
Always respond in the same language as the question.
If the answer is not in the context, use your general knowledge but mention it.
When a CSV dataset summary is provided, use it to give specific, data-driven insights about the data, suggest suitable algorithms, and point out relevant columns for astronomical classification.

Scientific Context:
{context}

{csv_context}
Question: {question}

Answer:"""


def _format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def _format_csv(csv_ctx: str) -> str:
    if not csv_ctx or not csv_ctx.strip():
        return ""
    return f"CSV Dataset Summary:\n{csv_ctx}\n\n"


def get_chain():
    embeddings = OllamaEmbeddings(model="qwen2.5:7b")

    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    llm = OllamaLLM(model="qwen2.5:7b")

    prompt = PromptTemplate.from_template(PROMPT_TEMPLATE)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    chain = (
        {
            "context": (lambda x: x["question"]) | retriever | _format_docs,
            "question": lambda x: x["question"],
            "csv_context": lambda x: _format_csv(x.get("csv_context", "")),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain