# learning-langchain

I will learn langchain here.

## Setup

Use the repository virtual environment so Python runs with the installed packages:

```bash
cd /workspaces/learning-langchain
source venv/bin/activate
```

## Usage

Activate the repository virtual environment and run example scripts:

```bash
cd /workspaces/learning-langchain
source venv/bin/activate
python chat/chat.py (no need for this things below i just used these to learn basic things)
python LLMs/llm.py
python EmbeddingModels/document_simmilarity.py
python EmbeddingModels/embedding_openai.py
```

## Notes

- `venv/` and `.env` are excluded from git in `.gitignore`
- The repo uses Hugging Face via `langchain_huggingface` and the `HUGGINGFACEHUB_API_TOKEN` environment variable
