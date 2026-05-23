# NOVAML Chat — Assistente de IA com RAG

Backend do assistente inteligente do NOVAML, plataforma No-Code de Machine Learning aplicado à astronomia. Construído com FastAPI, LangChain, ChromaDB e Ollama (qwen2.5:7b), rodando 100% localmente.

---

## Pré-requisitos

- Python 3.11+
- [Ollama](https://ollama.com/download) instalado e rodando
- Modelo qwen2.5:7b baixado no Ollama

### Baixar o modelo no Ollama
```bash
ollama pull qwen2.5:7b
```

---

## Instalação

### 1. Clonar o repositório
```bash
git clone https://github.com/LeonardoQuezado/novaml-chat.git
cd novaml-chat
```

### 2. Criar e ativar o ambiente virtual
```bash
python -m venv venv

# Windows
venv\Scripts\activate
```

### 3. Instalar dependências
```bash
pip install fastapi uvicorn langchain langchain-community langchain-chroma langchain-ollama langchain-text-splitters chromadb pypdf ollama
```

---

## Base de Conhecimento (PDFs)

Os PDFs não estão incluídos no repositório. Baixe e coloque na pasta `data/docs/`:

| Arquivo | Descrição | Link |
|--------|-----------|------|
| Hands-on-Machine-Learning.pdf | ML com Scikit-Learn, Keras e TensorFlow | Aurélien Géron |
| ISLR.pdf | Introduction to Statistical Learning | [Download](https://www.statlearning.com/s/ISLRv2_website.pdf) |
| 2207.05083v3.pdf | SDSS DR17 — Sloan Digital Sky Survey | [Download](https://arxiv.org/pdf/2207.05083) |
| 1904.07248v1.pdf | Machine Learning in Astronomy | [Download](https://arxiv.org/pdf/1904.07248) |
| 1601.00725v3.pdf | Galaxy Morphology Classification | [Download](https://arxiv.org/pdf/1601.00725) |
| 1711.07871v2.pdf | Decision Trees e Ensemble Methods | [Download](https://arxiv.org/pdf/1711.07871) |
| 2012.08906v2.pdf | AutoML Survey | [Download](https://arxiv.org/pdf/2012.08906) |

---

## Indexação dos PDFs

Rode **uma única vez** após colocar os PDFs na pasta `data/docs/`:

```bash
python rag/ingest.py
```

Esse processo gera os embeddings e salva no ChromaDB local (`chroma_db/`). Não precisa repetir a menos que adicione novos PDFs.

---

## Rodando o servidor

```bash
uvicorn main:app --reload
```

Servidor disponível em: `http://127.0.0.1:8000`

---

## Endpoints

### POST /chat
Envia uma pergunta ao assistente.

**Entrada:**
```json
{
  "question": "O que é regressão linear?"
}
```

**Saída:**
```json
{
  "answer": "Regressão linear é um método estatístico..."
}
```

### GET /health
Verifica se o servidor está rodando.

**Saída:**
```json
{
  "status": "ok"
}
```

---

## Estrutura do Projeto
```

novaml-chat/
├── rag/
│   ├── init.py
│   ├── chain.py       # monta o pipeline RAG
│   └── ingest.py      # indexa os PDFs no ChromaDB
├── data/
│   └── docs/          # coloque os PDFs aqui
├── main.py            # servidor FastAPI
├── .gitignore
└── README.md
```

---

## Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/)
- [LangChain](https://www.langchain.com/)
- [ChromaDB](https://www.trychroma.com/)
- [Ollama](https://ollama.com/) + qwen2.5:7b
- [Scikit-learn](https://scikit-learn.org/)

---

## Projeto

Desenvolvido para o NOVAML — trabalho da disciplina de Engenharia de Software, UFC — Departamento de Computação.
