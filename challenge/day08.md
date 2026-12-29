# Day 8 · Load and summarise source material

A LangChain Document keeps page_content separate from metadata. The PDF loader emits one document per page with a one-based page number. Text files produce one document each. HTML is parsed into readable text. For CSV, a row per document can preserve row numbers as metadata.

Run from challenge-project. No key is needed for inspection.

```bash
python day08_demo.py --inspect
python day08_demo.py --inspect --url https://docs.python.org/3/tutorial/controlflow.html
```

| Observed source | Documents | Metadata |
| --- | ---: | --- |
| recursion.pdf | 2 | source and pages 1, 2 |
| loops.txt | 1 | source |
| recursion.html | 1 | local HTML path |
| Python control flow tutorial | 1 | HTTPS URL |

## Comparing the two workflows

| Method | Calls for this example | What to inspect |
| --- | ---: | --- |
| Stuff the HTML into one prompt | 1 | Are the base case and example both retained? |
| Map each PDF page, then reduce | 3 | Does the final pass preserve facts from both pages? |
| Stuff the same PDF as a baseline | 1 | How does it compare with the two-page reduction? |

Stuff is a good first choice for short material. Map-reduce spends more calls to handle separate parts, but may drop qualifications when summaries are combined. The demo caps input length in characters, a rough guard rather than an exact token budget. Scans require OCR before extraction.

Run python day08_demo.py with a configured model to print each result and elapsed seconds. Compare the two PDF runs on the same input. Score one point each for the base case, smaller recursive input, rejection of negatives, factorial(4) = 24 and recursion depth. Mark any invented claim separately. A web versus PDF comparison alone confounds method and source.

**Measured so far.** The offline test verifies that one stuffed PDF request and three map-reduce requests reach the expected stages. Live latency and completeness have not been measured. More calls can add delay but cannot establish a winner without timing both runs.

[LangChain document loaders](https://docs.langchain.com/oss/python/integrations/document_loaders)
