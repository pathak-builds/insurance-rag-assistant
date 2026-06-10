import os
import streamlit as st

from utils.pdf_loader import extract_text_from_pdf
from utils.text_splitter import split_text
from utils.embeddings import create_embeddings
from utils.vector_store import save_vector_store
from utils.rag_pipeline import generate_answer


UPLOAD_DIR = "data/uploaded_pdfs"

os.makedirs(UPLOAD_DIR, exist_ok=True)


st.set_page_config(
    page_title="Insurance Document Assistant",
    layout="wide"
)

st.title("📄 Insurance Document Assistant")

st.sidebar.header("Upload Insurance PDF")

uploaded_file = st.sidebar.file_uploader(
    "Choose PDF",
    type=["pdf"]
)

process_btn = st.sidebar.button(
    "Process PDF"
)


if process_btn:

    if uploaded_file is None:
        st.sidebar.error("Please upload a PDF.")
    else:

        pdf_path = os.path.join(
            UPLOAD_DIR,
            uploaded_file.name
        )

        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.read())

        try:

            with st.spinner(
                "Extracting PDF..."
            ):

                text = extract_text_from_pdf(
                    pdf_path
                )

            if not text:
                st.error(
                    "PDF contains no text."
                )
                st.stop()

            with st.spinner(
                "Creating chunks..."
            ):
                chunks = split_text(text)

            with st.spinner(
                "Generating embeddings..."
            ):
                embeddings = create_embeddings(
                    chunks
                )

            with st.spinner(
                "Building FAISS index..."
            ):
                save_vector_store(
                    embeddings,
                    chunks
                )

            st.success(
                "PDF processed successfully!"
            )

        except Exception as e:
            st.error(str(e))


st.header("Ask Questions")

question = st.text_input(
    "Enter your question"
)

if st.button("Ask"):

    if not question.strip():
        st.warning(
            "Please enter a question."
        )

    else:

        try:

            with st.spinner(
                "Searching documents..."
            ):
                answer, context = generate_answer(
                    question
                )

            with st.expander(
                "Retrieved Context"
            ):
                st.write(context)

            st.subheader("Answer")

            st.write(answer)

        except FileNotFoundError:
            st.error(
                "No FAISS index found. Process a PDF first."
            )

        except Exception as e:
            st.error(str(e))