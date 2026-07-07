# 🍕 Pizza RAG Pipeline

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-⚡-00A67E?style=for-the-badge)](https://www.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-🤖-black?style=for-the-badge)](https://ollama.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-⚡-yellow?style=for-the-badge)](https://www.trychroma.com/)

A local, privacy-preserving **Retrieval-Augmented Generation (RAG)** Q&A engine built to demonstrate semantic search and LLM context grounding over restaurant reviews. 

This project showcases how to parse raw feedback data, generate high-dimensional vector embeddings, index them locally in a Chroma vector store, and perform semantically-grounded generation using a localized large language model (LLM).

---

## 🏗️ System Architecture

The following flow diagram illustrates the ingestion and retrieval pipeline of the project:

```mermaid
graph TD
    %% Ingestion Pipeline
    subgraph Data Ingestion & Indexing
        A[Realistic Restaurant Reviews.csv] -->|Pandas Ingestion| B[Document Parsing]
        B -->|Ollama Embeddings mxbai-embed-large| C[(Chroma Vector DB)]
    end

    %% Query & Inference Pipeline
    subgraph Query & Grounded Generation
        D[User Query] -->|Retriever Search k=5| C
        C -->|Top 5 Context Reviews| E[Prompt Template]
        D --> E
        E -->|System Context + Question| F[Ollama LLM llama3.2]
        F -->|Synthesized Grounded Answer| G[User Interface]
    end

    style C fill:#f9f,stroke:#333,stroke-width:2px
    style F fill:#bbf,stroke:#333,stroke-width:2px
```

---

## ✨ Features

* **100% Local Inference:** No external API keys or network dependencies required, ensuring complete data privacy.
* **Semantic Search Grounding:** Uses localized vector embeddings to retrieve relevant context matches rather than standard keyword searches.
* **Persistent Vector Store:** Leverages ChromaDB to index reviews once and persist them locally for instant lookup in subsequent runs.
* **Clean LangChain Architecture:** Built using LangChain Expressive Language (LCEL) chain pipelines for robust retrieval and LLM processing.

---

## 🛠️ Tech Stack & Models

* **Orchestration:** [LangChain](https://github.com/langchain-ai/langchain)
* **Embedding Model:** `mxbai-embed-large` via Ollama
* **LLM (Generator):** `llama3.2` via Ollama
* **Vector Database:** [Chroma](https://www.trychroma.com/) (Stored locally in `./pizza_db`)
* **Data Processing:** [Pandas](https://pandas.pydata.org/)

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.9+ and [Ollama](https://ollama.com/) installed on your machine.

Start Ollama and pull the required models:
```bash
# Pull the embedding model
ollama pull mxbai-embed-large

# Pull the large language model
ollama pull llama3.2
```

### 2. Installation
Clone this repository and set up a virtual environment:
```bash
# Clone the repository
git clone https://github.com/your-username/pizza-rag-pipeline.git
cd pizza-rag-pipeline

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the Pipeline
Simply execute the main application:
```bash
python main.py
```

> [!NOTE]
> On the first run, the system will read `Realistic Restaurant Reviews.csv`, embed all entries, and initialize the persistent database folder under `./pizza_db`. Subsequent runs will skip this step and query the persistent database directly for fast performance.

---

## 📂 Project Structure

* `main.py` - Core CLI loop handling user query input, RAG orchestration, and LLM output.
* `vector.py` - Handles document ingestion, chunk processing, local embedding generation, and Chroma DB integration.
* `Realistic Restaurant Reviews.csv` - The source dataset containing realistic pizza restaurant reviews, ratings, and metadata.
* `requirements.txt` - Python project dependencies.

---

## 🎓 Academic / Portfolio Value
This project demonstrates competency in:
* **Information Retrieval (IR)** pipelines and vector databases.
* **Prompt Engineering & Grounding** to prevent LLM hallucinations.
* **Resource-Constrained AI Integration** by hosting small parameters models locally.
