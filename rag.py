from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
loader=PyPDFLoader("gen ai notes.pdf")
file=loader.load()

splitter =RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50
)
chunks=splitter.split_documents(file)

# print(file)
print(len(chunks))
