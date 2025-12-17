# 🧠 MedChat

A local medical chatbot powered by retrieval-augmented generation (RAG) and local LLM inference.

medrag/
├─ app/                    # Application entry point & dependency injection
│  ├─ main.py
│  └─ __init__.py
│
├─ config/                 # Configuration (model name, hyperparameters, paths)
│  ├─ settings.py
│  └─ __init__.py
│
├─ ingestion/              # Document ingestion pipeline (load, split, build vector store)
│  ├─ loader.py            # Load text files (Medical Device IFU, manuals, FAQs)
│  ├─ splitter.py          # Chunking logic for long documents
│  ├─ vectorstore.py       # Create or load the Chroma vector database
│  └─ __init__.py
│
├─ retriever/              # RAG retrieval logic
│  ├─ retriever.py         # Query the vector store and return relevant chunks
│  └─ __init__.py
│
├─ local_llm/                    # Local LLM backend adapter (Ollama / GPT4All)
│  ├─ backends.py          # Unified interface for calling local LLMs
│  └─ __init__.py
│
├─ guard/                  # Safety & compliance guardrails
│  ├─ policy.py            # Refuse unsafe queries (diagnosis, medication, dosage)
│  └─ __init__.py
│
├─ ui/                     # Front-end (Gradio UI)
│  ├─ gradio_app.py        # Chat interface + RAG integration
│  └─ __init__.py
│
├─ docs/                   # Source documents (IFU, manuals, knowledge base) – optional
│  └─ Medical_Device_IFU_References.txt
│
├─ chroma_med/             # Persisted Chroma vector database (auto-generated)
│                          # → DO NOT commit this to Git
│
├─ requirements.txt        # Python dependencies
│
└─ README.md               # Project documentation & usage instructions


