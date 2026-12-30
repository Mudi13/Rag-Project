from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=10,
)

data = PyPDFLoader("Document_loaders/GRU.pdf")

docs = data.load()

chunks = splitter.split_documents(docs)

# for i in chunks:
#     print(i.page_content)
#     print()

print(chunks[0].page_content)
