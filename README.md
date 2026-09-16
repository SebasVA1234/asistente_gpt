# Document text extractor

Pulls the text out of PDF, DOCX and XLSX files and writes clean `.txt` ready to feed a
language model.

Retrieval pipelines need plain text, but source documents rarely arrive that way. This
handles the unglamorous first step: point it at a folder of mixed-format documents and
get back one text file per document, with the formatting noise stripped.

## Running it

```bash
poetry install
cp .env.example .env     # fill in keys and paths
./start.sh               # http://localhost:10000
```

Click **Load Data**. Extracted files land in `vector_store/`.

## Layout

```
app/
  controllers/     HTTP routes
  services/        Extraction per file type
  templates/       Interface
raw_data/          Source documents
vector_store/      Extracted .txt output
main.py            FastAPI entry point
```

Configuration comes from the environment — nothing is hardcoded, and `.env` is
git-ignored.

## Stack

FastAPI · Python · Poetry
