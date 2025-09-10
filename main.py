import os
import streamlit as st
import pickle
import time
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQAWithSourcesChain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import UnstructuredURLLoader
from langchain.embeddings import OllamaEmbeddings
from langchain.vectorstores import FAISS

st.title("News Research Tool 📈")
st.sidebar.title("News Article URL's")
urls = []
for i in range(1):
    url = st.sidebar.text_input(f"Enter URL {i+1}")
    urls.append(url)

process_url_clicked = st.sidebar.button("Process URL's")
file_path = "vectorindex_ollama.pkl"
main_placeholder = st.empty()
llm = Ollama(model="llama3:8b",temperature=0.9)

if process_url_clicked:
    # load data
    loader = UnstructuredURLLoader(urls=urls)
    main_placeholder.text("Data Loading...Started...✅✅✅")
    data = loader.load()
    # split data
    text_splitter = RecursiveCharacterTextSplitter(separators=['\n\n', '\n', '.', ','],chunk_size=900)
    main_placeholder.text("Text Splitter...Started...✅✅✅")
    docs = text_splitter.split_documents(data)
    # create embeddings
    embeddings = OllamaEmbeddings(model="llama3:8b")
    vectorstore_ollama = FAISS.from_documents(docs, embeddings)
    main_placeholder.text("Embedding Vector Started Building...✅✅✅")
    time.sleep(2)
    # save the Faiss index to a pickle file
    with open(file_path, "wb") as f:
        pickle.dump(vectorstore_ollama, f)

# Show question form only if vector index exists
if os.path.exists(file_path):
    with main_placeholder.form(key="question_form"):
        query = st.text_input("Question: ")
        submit_query = st.form_submit_button("Submit")
        
    if submit_query and query:
        with st.spinner("Processing your question..."):
            with open(file_path, "rb") as f:
                vectorstore = pickle.load(f)
                chain = RetrievalQAWithSourcesChain.from_llm(llm=llm, retriever=vectorstore.as_retriever())
                result = chain({"question": query}, return_only_outputs=True)
            # result will be a dictionary of this format --> {"answer": "", "sources": [] }
            st.header("Answer")
            st.write(result["answer"])

            # Display sources, if available
            sources = result.get("sources", "")
            if sources:
                st.subheader("Sources:")
                sources_list = sources.split("\n")  # Split the sources by newline
                for source in sources_list:
                    st.write(source)
        