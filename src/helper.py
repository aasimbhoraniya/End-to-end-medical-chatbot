from langchain_community.document_loaders import PyMuPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings


def load_pdf_file(Data):
    loader = DirectoryLoader(Data,
                             glob="*.pdf",
                             loader_cls=PyMuPDFLoader)
    
    documents = loader.load()

    return documents




def text_split(extracted_data):
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=20
        )
        text_chunks = text_splitter.split_documents(extracted_data)
        return text_chunks

def download_hugging_face_embeddings():
    # Note the 's' added to sentence-transformers
    embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
    return embeddings
