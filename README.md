# PDF RAG Search

A PDF-based question-answering project built with **LangChain**, **Hugging Face embeddings**, **FAISS**, and locally hosted LLMs through **Ollama**.

The repository includes a Jupyter Notebook workflow for document loading, text splitting, vector indexing, retrieval, and question answering, along with a Streamlit interface for interacting with an Ollama model.

## Features

- Load text and PDF documents
- Split documents into searchable chunks
- Generate embeddings with Hugging Face models
- Store and search embeddings using FAISS
- Query documents with an Ollama-powered LLM
- Experiment with RAG workflows in Jupyter Notebook
- Run a simple chat interface with Streamlit

## Tech Stack

| Technology | Purpose |
|---|---|
| LangChain | RAG orchestration and document processing |
| Hugging Face | Sentence embeddings |
| FAISS | Local vector similarity search |
| Ollama | Run local large language models |
| Streamlit | Interactive web interface |
| Jupyter Notebook | RAG development and experimentation |
| Python | Core implementation |

## Repository Structure

```text
pdf-rag-search/
├── app.py                                   # Ollama chatbot Streamlit app
├── cppQ&A.ipynb                             # RAG experiment notebook
├── cppQ&A copy.ipynb                        # Notebook copy
├── cppData.txt                              # Text dataset used for RAG experiments
├── NIPS-2017-attention-is-all-you-need-Paper.pdf
├── streamlitControlls.py                    # Streamlit UI examples
├── requirements.txt                         # Python dependencies
└── README.md
```

## How It Works

1. A text or PDF document is loaded using a LangChain document loader.
2. The document is split into smaller chunks.
3. Hugging Face sentence-transformer embeddings convert chunks into vectors.
4. FAISS stores the vectors for efficient similarity search.
5. Relevant chunks are retrieved for a user question.
6. An LLM generates a response using the retrieved context.

## Prerequisites

- Python 3.9 or later
- [Ollama](https://ollama.com/) installed locally
- A supported Ollama model downloaded

Install the Gemma model used by `app.py`:

```bash
ollama pull gemma2:9b
```

Make sure the Ollama service is running before starting the application:

```bash
ollama serve
```

## Installation

Clone the repository:

```bash
git clone https://github.com/kpatil2005/pdf-rag-search.git
cd pdf-rag-search
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Streamlit Chatbot

Start the Ollama-backed Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, enter a question, and receive a response from `gemma2:9b`.

## Running the Notebook

Start Jupyter Notebook:

```bash
jupyter notebook
```

Then open:

- `cppQ&A.ipynb` or
- `cppQ&A copy.ipynb`

Update the document path or input PDF/text file if you want to index a custom dataset.

## Example Use Cases

- Search information inside PDF documents
- Ask questions about research papers
- Build a local document knowledge base
- Create a private PDF question-answering assistant
- Experiment with retrieval-augmented generation

## Configuration

The model in `app.py` can be changed by replacing:

```python
llm = OllamaLLM(model="gemma2:9b")
```

For example:

```python
llm = OllamaLLM(model="llama3")
```

Make sure the selected model is installed locally:

```bash
ollama pull llama3
```

## Limitations

- Ollama must be running locally for the Streamlit app to respond.
- Model and embedding downloads require internet access or pre-cached assets.
- RAG quality depends on the document text, chunk size, embedding model, and retrieval settings.
- The included notebooks are exploratory and may require environment or path adjustments.

## Future Improvements

- Add PDF file upload in Streamlit
- Display retrieved source documents with answers
- Add configurable chunk size and overlap
- Support multiple Ollama models
- Persist the FAISS index
- Add chat history
- Provide Docker deployment support

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit and push your branch
5. Open a pull request

## License

No license has been added to this repository. Please contact the repository owner before using it for commercial purposes.

## Author

Created by [kpatil2005](https://github.com/kpatil2005)
