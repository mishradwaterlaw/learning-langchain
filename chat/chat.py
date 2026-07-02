import os
import sys

repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
venv_python = os.path.join(repo_root, "venv", "bin", "python")
if os.path.exists(venv_python) and os.path.abspath(sys.executable) != os.path.abspath(venv_python):
    os.execv(venv_python, [venv_python] + sys.argv)

from dotenv import load_dotenv
from hugface import build_chat_model

load_dotenv()  # Load environment variables from .env file

model = build_chat_model()
result = model.invoke("am i good at langchain?")
print(result.content)
