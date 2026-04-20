import os
import traceback 
import streamlit as st

from src.utils import save_uploaded_files
from src.loaders import load_documents_from_folder
from src.splitter import split_documents
from src.embeddings import get_embedding_model
from src.vectordb import create_vectorstore
from src.rag_chain import build_qa_chain

#UI Setup
st.set_page_config(page_title="MultiDoc RAG Chatbot", layout="wide")

st.title("🤖 Multi-Document RAG Chatbot")
st.write("Upload multiple CSV, Excel, Txt and JSON files, then ask questions based on the uploaded data.")

#Session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "selected_question" not in st.session_state:
    st.session_state.selected_question = ""

if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None

if "vectorstore_ready" not in st.session_state:
    st.session_state.vectorstore_ready = False

if "show_faq" not in st.session_state:
    st.session_state.show_faq = True


#Sidebar
st.sidebar.header("📂 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Upload CSV, Excel, JSON, Txt files",
    type=["csv", "xlsx", "xls", "json", "txt"],
    accept_multiple_files=True
)

process_button = st.sidebar.button("⚡Process Documents")


#Clear Data
if st.sidebar.button("🗑 Clear Uploaded Data"):
    import shutil
    import time
    from config import UPLOAD_DIR, VECTOR_DB_DIR

    if os.path.exists(UPLOAD_DIR):
        try:
            shutil.rmtree(UPLOAD_DIR)
        except PermissionError:
            time.sleep(1)
            shutil.rmtree(UPLOAD_DIR, ignore_errors=True)

    if os.path.exists(VECTOR_DB_DIR):
        try:
            shutil.rmtree(VECTOR_DB_DIR)
        except PermissionError:
            time.sleep(1)
            shutil.rmtree(VECTOR_DB_DIR, ignore_errors=True)

    st.session_state.qa_chain = None
    st.session_state.vectorstore_ready = False
    st.session_state.selected_question = ""

    st.success("✅ All previous data cleared successfully.")
    st.rerun()


# =========================
# Processing Pipeline
# =========================
if process_button:
    if uploaded_files:
        try:
            with st.spinner("Saving uploaded files..."):
                save_uploaded_files(uploaded_files)

            with st.spinner("Loading documents..."):
                documents = load_documents_from_folder("uploads")

            if not documents:
                st.warning("No readable data found in uploaded files.")
            else:
                st.success(f"Loaded {len(documents)} document records.")

                with st.spinner("Splitting documents into chunks..."):
                    chunks = split_documents(documents)

                st.success(f"Created {len(chunks)} chunks.")

                with st.spinner("Generating embeddings and building vector DB..."):
                    embeddings = get_embedding_model()
                    vectorstore = create_vectorstore(chunks, embeddings)

                with st.spinner("Building QA chain..."):
                    qa_chain = build_qa_chain(vectorstore)

                st.session_state.qa_chain = qa_chain
                st.session_state.vectorstore_ready = True

                st.success("✅ Chatbot is ready! You can now ask questions.")

        except Exception as e:
            st.error(f"Error while processing documents: {e}")
    else:
        st.warning("Please upload at least one file.")


# =========================
# Ask Questions
# =========================
st.subheader("💬 Ask Questions")

#FAQs
if st.session_state.show_faq:
    st.markdown("💡 Try these FAQs Questions:")

    suggestions = [
        "What is this dataset about?",
        "Summarize the uploaded data",
        "What are the important columns?",
        "Give insights from this data",
        "What analysis can be done?",
    ]

    cols = st.columns(3)

    for i, suggestion in enumerate(suggestions):
        if cols[i % 3].button(suggestion):
            st.session_state.selected_question = suggestion
            st.session_state.show_faq = False
            st.rerun()


default_question = st.session_state.selected_question

user_question = st.text_input(
    "Enter your question:",
    value=default_question,
)

# =========================
# Ask Button Logic
# =========================
if st.button("Ask"):

    #Hide FAQ immediately
    st.session_state.show_faq = False

    if user_question:
        if st.session_state.qa_chain:
            try:
                with st.spinner("Thinking..."):
                    response = st.session_state.qa_chain.invoke({
                        "query": user_question,
                        "chat_history": st.session_state.chat_history
                    })

                # DEBUG (optional)
                # st.write(response)

                st.markdown("## Answer")

                #Handle ALL response types
                if isinstance(response, dict):
                    answer = response.get("result", str(response))
                elif isinstance(response, tuple):
                    answer = response[0]
                else:
                    answer = str(response)

                st.write(answer)

                #Save chat history
                st.session_state.chat_history.append((user_question, answer))

                #💡Suggestions
                st.markdown("### 💡 Want to explore more?")
                st.markdown("""
- Try asking for **summary of the data**
- Ask for **insights or trends**
- Identify **important columns/features**
- Ask what **analysis can be performed**
- Explore **machine learning possibilities**
""")

                st.session_state["selected_question"] = ""

            except Exception as e:
                print(traceback.format_exc())
                st.error(f"Error while answering question: {e}")

        else:
            st.warning("Please upload and process documents first.")
    else:
        st.warning("Please enter a question.")