from langchain_community.document_loaders import PyPDFLoader ,TextLoader
from langchain_text_splitters import TokenTextSplitter


splitter = TokenTextSplitter(
    chunk_size=2000,
    chunk_overlap=10,
)

data = PyPDFLoader("Document_loaders/GRU.pdf")

docs = data.load()

chunks = splitter.split_documents(docs)

# for i in chunks:
#     print(i.page_content)
#     print()

print(chunks[0])
