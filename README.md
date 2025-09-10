# ContentQuery AI: Code Explanation

This document explains the functionality and concepts behind the Streamlit-based ContentQuery AI tool implemented in `main.py`.

## Overview

ContentQuery AI allows users to input news article URLs, process and embed their content using Ollama's LLM and embeddings, store them in a FAISS vector database, and then query the database for answers and sources using RetrievalQA.

---

## Key Concepts & Terms

### 1. **Streamlit**

A Python library for building interactive web apps. Used here for the UI, including sidebar inputs, buttons, and displaying results.

### 2. **Ollama**

A local LLM (Large Language Model) provider. Used for both generating embeddings and answering queries. The model used is `llama3:8b`.

### 3. **FAISS**

A library for efficient similarity search and clustering of dense vectors. Used to store and search document embeddings.

### 4. **Embeddings**

Numerical representations of text that capture semantic meaning. Here, `OllamaEmbeddings` generates embeddings for document chunks.

### 5. **RetrievalQAWithSourcesChain**

A LangChain component that retrieves relevant documents from a vector store and uses an LLM to answer questions, providing both answers and sources.

### 6. **UnstructuredURLLoader**

Loads and parses content from provided URLs into text documents.

### 7. **RecursiveCharacterTextSplitter**

Splits large documents into smaller chunks for efficient embedding and retrieval.

---

## Step-by-Step Code Explanation

### 1. **User Input (Sidebar)**

- Users enter up to 3 news article URLs in the sidebar.
- A button (`Process URL's`) triggers the processing of these URLs.

### 2. **Data Loading & Preprocessing**

- When the button is clicked:
  - URLs are loaded using `UnstructuredURLLoader`.
  - The loaded data is split into chunks using `RecursiveCharacterTextSplitter` for better embedding and retrieval.

### 3. **Embeddings & Vector Store**

- Each chunk is converted into an embedding using `OllamaEmbeddings`.
- These embeddings are stored in a FAISS vector database (`vectorstore_ollama`).
- The vector store is saved to disk as a pickle file (`vectorindex_ollama.pkl`) for later retrieval.

### 4. **Question Input & Submission**

- The main area displays a form for the user to input a question and submit it.
- On submission, the tool loads the FAISS vector store from disk.

### 5. **Retrieval & Answer Generation**

- The user's question is processed using `RetrievalQAWithSourcesChain`:
  - Relevant document chunks are retrieved from the vector store.
  - The LLM (`Ollama`) generates an answer based on the retrieved documents.
  - Both the answer and the sources are displayed to the user.

---

## Detailed Term Explanations

- **LLM (Large Language Model):** A neural network trained on large text corpora to understand and generate human-like text.
- **Embeddings:** Vector representations of text, enabling semantic search and similarity comparison.
- **FAISS:** Enables fast similarity search among high-dimensional vectors, crucial for retrieval tasks.
- **LangChain:** A framework for building applications with LLMs, supporting chains, retrieval, and more.
- **Pickle:** Python's serialization library, used here to save and load the vector store efficiently.

---

## Workflow Summary

1. User enters URLs and clicks "Process URL's".
2. Tool loads and splits articles, generates embeddings, and stores them in FAISS.
3. User enters a question and submits.
4. Tool retrieves relevant chunks and generates an answer with sources using Ollama.

---

## Requirements

- Python
- Streamlit
- LangChain
- Ollama (local model)
- FAISS

---

## Command to run

```bash
streamlit run main.py
```

---

## Customization

- Change the number of URLs or chunk size as needed.
- Use different Ollama models by changing the `model` parameter.
- Extend to support more document types or advanced retrieval chains.

---

## Conclusion

ContentQuery AI demonstrates a practical workflow for extracting, querying, and analyzing web content using local LLMs, embeddings, and vector search, all wrapped in an interactive Streamlit app.

## to create Real time application

![alt text](image.png)
