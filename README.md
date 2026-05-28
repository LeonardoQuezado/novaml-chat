# NOVAML Chat — Assistente de IA com RAG

Backend do assistente inteligente do NOVAML, plataforma No-Code de Machine Learning aplicado à astronomia. Construído com FastAPI, LangChain, ChromaDB e Ollama (qwen2.5:7b), rodando 100% localmente.

Suporta perguntas livres sobre algoritmos e astronomia (com base em literatura científica) e análise de datasets CSV astronômicos via upload.

---

## Pré-requisitos

- Python 3.11+
- [Ollama](https://ollama.com/download) instalado e rodando
- Git

---

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/LeonardoQuezado/novaml-chat.git
cd novaml-chat
```

### 2. Baixar o modelo no Ollama

```bash
ollama pull qwen2.5:7b
```

> Isso pode levar alguns minutos (~4 GB). Para confirmar: `ollama list`

### 3. Criar e ativar o ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python -m venv venv
source venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install fastapi uvicorn langchain langchain-community langchain-chroma langchain-ollama langchain-text-splitters chromadb pypdf ollama pandas python-multipart
```

---

## Base de Conhecimento (PDFs)

Os PDFs  estão incluídos no repositório. Mas qualquer erro, baixe e coloque na pasta `data/docs/`:

| Arquivo | Descrição | Link |
|--------|-----------|------|
| Hands-on-Machine-Learning.pdf | ML com Scikit-Learn, Keras e TensorFlow | Aurélien Géron |
| ISLR Seventh Printing.pdf | Introduction to Statistical Learning | [Download](https://www.statlearning.com/s/ISLRv2_website.pdf) |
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

O terminal vai exibir o progresso e ao final:

```
Carregando: Hands-on-Machine-Learning.pdf
...
Total de chunks gerados: 5959
Indexação concluída!
```

> Só precisa repetir se adicionar novos PDFs.

---

## Rodando o servidor

```bash
uvicorn main:app --reload
```

Saída esperada:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

---

## Testando com o Swagger (recomendado)

O FastAPI gera automaticamente uma interface visual para testar todos os endpoints.

**Acesse:** `http://127.0.0.1:8000/docs`

---

### Passo 1 — Verificar saúde do servidor

1. Clique em **`GET /health`**
2. Clique em **Try it out** → **Execute**
3. Resposta esperada:
```json
{ "status": "ok" }
```

---

### Passo 2 — Chat simples (sem CSV)

1. Clique em **`POST /chat`**
2. Clique em **Try it out**
3. No campo `Request body`, coloque:
```json
{
  "question": "Qual algoritmo é melhor para classificar estrelas, galáxias e quasares?"
}
```
4. Clique em **Execute** e aguarde a resposta do modelo

---

### Passo 3 — Upload de CSV astronômico

> Dataset recomendado para teste: **Stellar Classification Dataset (SDSS17)**
> Pesquise no Kaggle por `Stellar Classification Dataset SDSS17` e baixe o arquivo `star_classification.csv`.
> Contém 100.000 objetos celestes (STAR / GALAXY / QSO) com colunas fotométricas do SDSS.

1. Clique em **`POST /upload-csv`**
2. Clique em **Try it out**
3. Clique em **Choose File** e selecione seu arquivo `.csv`
4. Clique em **Execute**
5. Copie o `session_id` retornado na resposta:
```json
{
  "session_id": "5558687f-c43c-4aa5-9de5-b56317b33071",
  "summary": "Dimensões: 100000 linhas × 18 colunas\nColunas: obj_ID, alpha, delta, u, g, r, i, z, ..."
}
```

---

### Passo 4 — Chat com contexto do CSV

1. Clique em **`POST /chat`**
2. Clique em **Try it out**
3. Use o `session_id` copiado no passo anterior:
```json
{
  "question": "Com base no meu dataset, qual algoritmo você recomenda para classificar os objetos celestes e quais colunas são mais importantes?",
  "session_id": "5558687f-c43c-4aa5-9de5-b56317b33071"
}
```
4. Clique em **Execute**

O assistente vai combinar o conhecimento dos PDFs científicos com os dados reais do seu CSV para dar uma resposta específica sobre o seu dataset.

---

## Endpoints

### POST /chat

Envia uma pergunta ao assistente. Com `session_id`, o contexto do CSV carregado é incluído na resposta.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `question` | string | sim | Pergunta em qualquer idioma |
| `session_id` | string | não | ID retornado pelo `/upload-csv` |

**Resposta:**
```json
{ "answer": "..." }
```

---

### POST /upload-csv

Recebe um arquivo `.csv` e retorna um resumo automático do dataset e um `session_id` para uso nas próximas perguntas.

O resumo inclui: dimensões, colunas, tipos de dados, primeiras 5 linhas, estatísticas descritivas e distribuição da coluna de classe (quando presente).

**Resposta:**
```json
{
  "session_id": "uuid...",
  "summary": "Dimensões: 100000 linhas × 18 colunas\n..."
}
```

---

### GET /health

Verifica se o servidor está no ar.

```json
{ "status": "ok" }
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
- [Pandas](https://pandas.pydata.org/)

---

## Problemas comuns

| Erro | Causa | Solução |
|------|-------|---------|
| `ChromaDB não encontrado` | `ingest.py` não foi executado | Rode `python rag/ingest.py` |
| `Serviço de IA indisponível` | Ollama não está rodando | Execute `ollama serve` em outro terminal |
| `ModuleNotFoundError` | Dependência faltando | Rode novamente o passo 4 da instalação |
| `venv\Scripts\activate` não funciona | Política de execução no Windows | Execute `Set-ExecutionPolicy RemoteSigned` como administrador |

---

## Projeto

Desenvolvido para o NOVAML — trabalho da disciplina de Engenharia de Software, UFC — Departamento de Computação.

**Equipe:**
- Davi Teixeira Silva — Quality Assurance
- Jander Nunes Soares — Gerente de Projeto
- Lazuli Costa de Andrade — Desenvolvedor Back-End
- Leonardo Quezado de Meneses — IA Engineer
- Maurycio Kemesson Nascimento Brito — Desenvolvedor Front-End
- Nathalia Moura Cardoso — Desenvolvedor Front-End
