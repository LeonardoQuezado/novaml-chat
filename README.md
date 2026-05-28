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
pip install fastapi uvicorn langchain langchain-community langchain-chroma langchain-ollama langchain-text-splitters chromadb pypdf ollama pandas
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
Envia uma pergunta ao assistente. Se `session_id` for fornecido, o assistente usa o CSV carregado como contexto adicional.

**Entrada (sem CSV):**
```json
{
  "question": "Qual algoritmo usar para classificar estrelas e galáxias?"
}
```

**Entrada (com CSV):**
```json
{
  "question": "Quais colunas do meu CSV são mais relevantes para classificação?",
  "session_id": "uuid-retornado-pelo-upload"
}
```

**Saída:**
```json
{
  "answer": "Com base nos dados do seu CSV..."
}
```

---

### POST /upload-csv
Faz upload de um arquivo CSV astronômico (ex: dados do SDSS). Retorna um `session_id` para usar nas próximas perguntas.

**Entrada:** `multipart/form-data` com campo `file` (.csv)

**Saída:**
```json
{
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "summary": "Dimensões: 10000 linhas × 18 colunas\nColunas: objID, ra, dec, ..."
}
```

---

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
│   ├── __init__.py
│   ├── chain.py        # pipeline RAG com suporte a CSV
│   ├── csv_handler.py  # processamento e sessões de CSV
│   └── ingest.py       # indexa os PDFs no ChromaDB
├── data/
│   └── docs/           # coloque os PDFs aqui
├── main.py             # servidor FastAPI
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
