from docling.document_converter import DocumentConverter
import json

from docling.document_converter import DocumentConverter

source = "https://www.python.org/about/gettingstarted/"  # document per local path or URL
converter = DocumentConverter()
result = converter.convert(source)
# Exporting the result to markdown
markdown_output = result.document.export_to_markdown()
print(markdown_output)  # output: "## Docling Technical Report[...]"

output_file_path = "webpage.md"
with open(output_file_path, "w") as f:
    f.write(result.document.export_to_markdown())
print(f"Document exported to {output_file_path}")
# The document is now converted and saved as a markdown file.

dict_output = result.document.export_to_dict()  # you can also export to other formats like HTML, JSON, etc. 
json_output_file_path = "webpage.json"
with open(json_output_file_path, "w") as f:
    json.dump(dict_output, f, indent=4)

print(f"Document exported to {json_output_file_path}")
# The document is now converted and saved as a JSON file.