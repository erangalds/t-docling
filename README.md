# Introduction to IBM Docling

Hey everyone, we all know how popular AI Retrieval Augmented Generation is these days. Well, there, we first need to extract data from the data sources and get them loaded up into a *vector dataase*. Extracting Data from the data source is one of the biggest problems we face in RAG when we have data sources such as PDF, MS WORD, MS Excel, Images, HTML etc. Therefore, we can see a lot of different tools in available now to handle different types of data files (i.e PDF --> PyPDF, PyMuPDF) etc. But most of these document parsers lack capability to handle documents with complex layouts and tables, images. While searching for tools for data extractiong I came across an open source library developed by IBM. Its name is `docling`. I thought, to share my learnings on `docling` with you all.

IBM DocLing is an open-source Python library designed to simplify the complex task of document parsing and understanding. Unlike traditional OCR (Optical Character Recognition), which primarily converts images of text into machine-readable text, DocLing goes a step further. It aims to understand the semantic structure of a document, extracting not just text, but also its layout, tables, images, and other key components, preserving their relationships.

## What is  is DocLing?
At its core, DocLing transforms heterogeneous document formats (like PDFs, Word documents, PowerPoints, HTML, and even images) into a unified, structured representation called a DocLingDocument object. This object acts as a rich, intelligent data model of your document, making it easy for downstream applications, especially Artificial Intelligence (AI) and Machine Learning (ML) models, to consume and interpret the information.

**Key Benefits:**

+ **Simplifies Document Processing:** Automates the extraction of complex structures from various document types.
+ **Prepares Data for AI:** Provides clean, structured data perfect for Retrieval-Augmented Generation (RAG), knowledge bases, and advanced analytics, making your documents "AI-ready."
+ **Handles Diverse Formats:** A single, powerful library to process a wide range of common document types, including PDFs, DOCX, PPTX, XLSX, HTML, and various image formats.
+ **Open-Source:** Being an open-source project under the MIT license, DocLing offers transparency, extensibility, and benefits from community contributions.

## Use Cases and Applications

Document parsing is crucial for AI/ML because raw, unstructured documents are inherently difficult for algorithms to understand and process effectively. DocLing bridges this gap by turning chaotic, human-readable data into organized, machine-interpretable insights. When I looked for example use cases, I came across below. While I am going to list them down for our knowledge. I am expecting to work on each of the use case an mini projects, when I find some time. So just read the below. But I will try to examplain more about how to implement each use case separately. 

**Examples:**

+ **Retrieval-Augmented Generation (RAG):** DocLing can extract relevant sections or "chunks" from a vast knowledge base of documents. These structured chunks can then be fed into a Large Language Model (LLM) as context, enabling the LLM to generate more accurate, factual, and contextual responses.

+ **Knowledge Base Creation:** Automatically populating databases, knowledge graphs, or enterprise search indexes from internal reports, technical manuals, research papers, or legal documents.

+ **Automating Workflows:** Extracting specific data points (e.g., invoice numbers, dates, addresses, line items) from business documents to automate data entry, financial processing, or compliance checks.

+ **Content Summarization and Analysis:** Breaking down long documents into key sections and extracting critical information for summarization or in-depth analysis.

+ **Legal and Compliance:** Analyzing legal documents or contracts to identify specific clauses, terms, or obligations for auditing and compliance purposes.

## Core Concepts and Terminology

First things we nneed to understand are the core concepts and terminology used in DocLing.. This will help us to effectively use `docling`. 

+ **`DocLingDocument`:** This is the central data structure in Docling. Its built using `pydantic` python library. After a document is parsed, its entire content and structure are represented as an instance of the `DocLingDocument` class object. It's a rich, hierarchical model that captures more than just plain text. 

+ **Content Items:** As I mentioned before, Docling captures more than just plain text. The granular pieces of content extracted from the document are stored within the `DocLingDocument`. They are:

    + **Text:** This field contains all textual representations, such as *paragraphs, section headings, list items, and captions*. Each text item retains information about its **type and location**.

    + **Tables:** All tabular data found in the document is extracted and represented. DocLing excels at preserving the **logical structure of tables, including rows, columns, and cell relationships**.

    + **Pictures:** Images embedded within the document are extracted. Depending on configuration, DocLing can also provide descriptions or classifications for these images.

    + **Key-Value Items:** For certain document types or configurations, DocLing can identify and extract key-value pairs (e.g., "Invoice Date: 2025-07-09").

+ **Content Structure:** Beyond individual content items, DocLing understands and represents the hierarchical and semantic relationships within a document:

    + **Body:** Represents the **main content flow** of the document, typically excluding headers and footers.

    + **Furniture:** Refers to elements that are not part of the main body, such as **page numbers, running headers, and footers**.

    + **Groups:** Logical groupings of content, such as **chapters, sections, sub-sections, or lists**, forming a **tree-like structure** that reflects the document's organization.

 
+ **Pipelines and Converters:** DocLing uses internal processing pipelines to analyze and extract information from documents. The primary class you'll interact with to initiate this parsing process is the **`DocumentConverter`**. It orchestrates the entire conversion workflow.

+ **Supported Input and Output Formats:** DocLing is highly versatile, supporting a wide array of input formats and allowing export to structured, AI-friendly formats:

    + **Input Formats:** PDF, DOCX, PPTX, XLSX, HTML, WAV, MP3, and various image formats (PNG, TIFF, JPEG).

    + **Output Formats:** Markdown, HTML, JSON (representing the DocLingDocument object), and plain text.

