from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_community.vectorstores import FAISS

docs = [
    Document(page_content="Enterprise AI Policy: Remote work is allowed 3 days per week. Annual paid leave is 24 days. Security audits are conducted quarterly.", metadata={"source": "company_policy.pdf"})
]

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = text_splitter.split_documents(docs)

print("Generating embeddings and saving to FAISS...")
embeddings = FastEmbedEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_db = FAISS.from_documents(chunks, embeddings)
vector_db.save_local("faiss_index")
print("SUCCESS! FAISS database created!")
