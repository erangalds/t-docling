# Getting Started with Docling

Hey everyone, now, we know a little about what **Docling** is and what are the use cases etc. Let us know start to use it. First things first. It's better to create a separate python environment for this lab. 

```python 
# Creating a separate conda environment
conda create --name l-docling python=3.12
# Listing the cond environments
conda env list
# Activating the environment
conda activate l-docling
# Let's now install docling
python -m pip install docling
# That's it. 
```

**Important Note on Model Artifact Downloads:**

The first time you use DocLing (i.e., when you run a conversion for the first time), it will automatically download necessary AI models. These models are crucial for tasks like layout analysis, table recognition, and more. This initial download might take a few minutes depending on your internet connection and the size of the models.

Once downloaded, these models are cached locally on your machine (typically in a hidden directory like ~/.cache/docling/models on Linux/macOS or a similar location on Windows). This means that subsequent runs will be much faster as DocLing will use the cached models. This also enables DocLing to run in air-gapped environments (without an internet connection) after the initial setup.

## Basic Document Conversion

The most fundamental task in DocLing is converting a document from its original format into a structured DocLingDocument object. From this object, you can then export the content into various AI-friendly formats like Markdown or JSON.

**Example 1: Converting a PDF into Markdown**

I am going to use a pdf document available online. The document is IBM Docling library report itself. [Docling Report](https://arxiv.org/pdf/2408.09869). It has a complex structure. Let me show you now how to convert that into markdown. 

`01-convert-pdf-to-markdown.py`

```python
from docling.document_converter import DocumentConverter
import json

from docling.document_converter import DocumentConverter

source = "https://arxiv.org/pdf/2408.09869"  # document per local path or URL
# Create a DocumentConverter instance
converter = DocumentConverter()
result = converter.convert(source)
# Exporting the result to markdown
markdown_output = result.document.export_to_markdown()
print(markdown_output)  # output: "## Docling Technical Report[...]"

output_file_path = "output.md"
with open(output_file_path, "w") as f:
    f.write(result.document.export_to_markdown())
print(f"Document exported to {output_file_path}")
# The document is now converted and saved as a markdown file.

dict_output = result.document.export_to_dict()  # you can also export to other formats like HTML, JSON, etc. 
json_output_file_path = "output.json"
with open(json_output_file_path, "w") as f:
    json.dump(dict_output, f, indent=4)

print(f"Document exported to {json_output_file_path}")
# The document is now converted and saved as a JSON file.
```

When I run this it will generate two things. One, the extracted content written into a markdown file (`output.md`). Second it will write the extracted document structure into a JSON file (`output.json`). 

**Example 2: Converting a MS Word into a Markdown**

I know we have seen pdfs getting converted to markdown many times with other tools. Therefore, let me now show you how to convert a MS Word document into markdown the same way. 

`02-convert-msword-to-markdown.py`

```python
from docling.document_converter import DocumentConverter
import json

from docling.document_converter import DocumentConverter

source = "intro-ibm-docling.docx"  # document per local path or URL
converter = DocumentConverter()
result = converter.convert(source)
# Exporting the result to markdown
markdown_output = result.document.export_to_markdown()
print(markdown_output)  # output: "## Docling Technical Report[...]"

output_file_path = "word.md"
with open(output_file_path, "w") as f:
    f.write(result.document.export_to_markdown())
print(f"Document exported to {output_file_path}")
# The document is now converted and saved as a markdown file.

dict_output = result.document.export_to_dict()  # you can also export to other formats like HTML, JSON, etc. 
json_output_file_path = "word.json"
with open(json_output_file_path, "w") as f:
    json.dump(dict_output, f, indent=4)

print(f"Document exported to {json_output_file_path}")
# The document is now converted and saved as a JSON file.
```

Similar to the previous example, this will generate two things. Markdown file (`word.md`) and JSON file (`word.json`). 

## Using Command Line Interface (CLI)

Let me show you how to convert files using the Docling CLI. We can use the `docling` command to with `convert` option to get the convertion done.

```bash
# Convert a PDF to Markdown using CLI
docling convert sample.pdf sample_cli.md --output-format md

# Convert a DOCX to JSON using CLI
docling convert report.docx report_cli.json --output-format json
```

## Exploring the `DocLingDocument` Object

The real power of Docling is in the `DocLingDocument` object. Once we have this object, we can programmatically access its content items (which I explained earlier). 

Let me now show you how to access the Extracted Text and Tables. 

```python









