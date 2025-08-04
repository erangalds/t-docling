# Docling Architecture

![IBM Docling](../images/docling_arch.png)

IBM `Docling` is capable to convert many different types of documents. As shown in the above figure, you can see we can give either a pdf, MS Word document, or a document of some other format into `docling`. Depending on the type of the document the *document converter* knows which *backend* to use in order to parse the document and which *pipeline* to use for ochestrating the execution, along with the relevant options. 

Once the convertion is completed the result contains someting called the *docling document*. This is the fundamental representation of the document under `docling`. 

## Docling Document

With Docling V2, they have introduced a *unified document representation* format called `DoclingDocument`. This is defined as a `pydantic` data type. This new representation enable to represent many common features common to documents, such as:

+ Text, Tables, Pictures etc.
+ Document hierarchy with sections and groups
+ Disambiguation between main body and headers, footers (furniture)
+ Layout information (i.e. bounding boxes) for all items, if available.
+ Provenance information

