from langchain_docling import DoclingLoader

FILE_PATH = "https://www.python.org/about/gettingstarted/"  # document per local path or URL
loader = DoclingLoader(file_path=FILE_PATH)
documents = loader.load()
# The document is now loaded and can be used in LangChain workflows.
print(f'Number of Documents: {len(documents)}')

# Print the metadata of the loaded documents
first_doc_metadata = documents[0].metadata
print(f'First Document Metadata: {first_doc_metadata}')

# Example of how to use the loaded documents
for doc in documents:
    print(f'Source:\n {doc.metadata["source"]}')  # Print the source of each document
    #print(f'Page:\n {doc.metadata["page"]}')  # Print the page of each document
    print(f'Content:\n {doc.page_content}')  # Print the content of each document
    print('\n\n')
    
# You can now use these documents in LangChain workflows, such as creating a vector store or using them in a chain.


