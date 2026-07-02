import os
import sys

repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
venv_python = os.path.join(repo_root, "venv", "bin", "python")
if os.path.exists(venv_python) and os.path.abspath(sys.executable) != os.path.abspath(venv_python):
    os.execv(venv_python, [venv_python] + sys.argv)

from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

embedding_model = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-mpnet-base-v2",
    task="feature-extraction",
)

result = embedding_model.embed_query("Am i good enough now?")
print(str(result))

# outputs a vector representing the input text "Am i good enough now?"

documents = ["haha", "kolkata", "i like it better when i am with you", "oshiete oshieteyoo "]
resultd = embedding_model.embed_documents(documents)
print(str(resultd))
