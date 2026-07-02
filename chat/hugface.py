import os
import sys

repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
venv_python = os.path.join(repo_root, "venv", "bin", "python")
if os.path.exists(venv_python) and os.path.abspath(sys.executable) != os.path.abspath(venv_python):
    os.execv(venv_python, [venv_python] + sys.argv)

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

HUGGINGFACE_ENDPOINT_CONFIG = {
    "repo_id": "microsoft/Phi-3-mini-4k-instruct",
    "task": "text-generation",
    "provider": "featherless-ai",
}


def build_chat_model():
    llm = HuggingFaceEndpoint(**HUGGINGFACE_ENDPOINT_CONFIG)
    return ChatHuggingFace(llm=llm)


if __name__ == "__main__":
    model = build_chat_model()
    result = model.invoke("am i good at langchain?")
    print(result.content)



