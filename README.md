# Graph-based RAG System (Knowledge Graph + LLM)

##  Project Description

This project implements a **graph-guided Retrieval-Augmented Generation (RAG) system**, combining:

*  **Automatic information extraction from PDF documents** (text + OCR)
*  **Knowledge graph construction** using **Neo4j**
*  **Contextual retrieval** based on the knowledge graph and embeddings
*  **Answer generation** using an **online, free Large Language Model (Mistral via Hugging Face Inference API)**

The main objective is to generate **accurate and context-aware answers** to user questions by leveraging both unstructured documents and a structured semantic knowledge graph.

---

##  System Architecture

1. **Extraction**:

   * Text extraction from PDF documents
   * OCR for scanned documents

2. **NLP & Structuring**:

   * Named Entity Recognition using **spaCy (fr_core_news_md)**
   * Creation of nodes and relationships in **Neo4j**

3. **RAG Pipeline**:

   * Entity retrieval from the knowledge graph
   * Context construction
   * Answer generation using a **Large Language Model**

---

##  Project Structure

```
knowledge_graph_rag/
│
├── app.py                  # Main entry point
├── requirements.txt        # Python dependencies
├── extraction/             # PDF extraction & OCR
├── knowledge_graph/        # Neo4j connection and graph construction
├── embeddings/             # Embedding generation and management
├── rag/                    # RAG pipeline and tests
├── llm/                    # LLM interface (Hugging Face)
├── data/                   # Input PDFs and extracted text
└── README.md
```

---

##  Requirements

* **Python 3.9+**
* **Neo4j Desktop or Neo4j Server**
* **Hugging Face account (free)**
* Windows / Linux / macOS

---

##  hugging face token

 HF_TOKEN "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"
 
##  Installation

###  Clone the repository

```bash
git clone https://github.com/ouiam1550/RAG_Knowledge_Graph.git
cd RAG_Knowledge_Graph
```

###  Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

###  Install dependencies

```bash
pip install -r requirements.txt
```

###  Download the spaCy French model

```bash
python -m spacy download fr_core_news_md
```

---

##  Neo4j Configuration

* Start Neo4j
* Create a local database
* Update credentials in the code:

```python
Neo4jConnector(
    uri="bolt://localhost:7687",
    user="neo4j",
    password="your_password"
)
```

---

##  Running the Project

### Run the complete pipeline (Extraction → Graph → RAG)

```bash
python app.py
```

The pipeline automatically performs:

1. Text extraction from PDFs
2. Entity extraction
3. Knowledge graph construction in Neo4j
4. Context retrieval
5. Answer generation using the LLM

---

##  Example Output

```
Question: What is Retrieval-Augmented Generation?

Context used:
- Entity: Retrieval-Augmented Generation
- Entity: Knowledge Graph

Generated answer:
RAG is an approach that combines information retrieval with text generation...
```

---

##  Security

* API keys are managed via **environment variables**
* No secrets are committed to the GitHub repository

---

##  Future Improvements

* Web interface (Streamlit / FastAPI)
* Automatic graph enrichment
* Multilingual support
* Cypher query optimization

---

##  Author

**Ouiam Hendor**
Academic Project – Graph-based Retrieval-Augmented Generation System


