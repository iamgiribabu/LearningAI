# AI Engineering -- Python Virtual Environment Setup

This guide sets up a dedicated Python environment named **`LeaningAi`**
for AI Engineering practice on Windows using VS Code and Git Bash.

> **Compatibility note:** Python 3.15.2 may not yet be supported by
> every AI/ML package or have prebuilt wheels for all dependencies. If
> installation fails, use a supported Python version such as 3.14 (or
> the version specified by the package maintainers) and recreate the
> environment with that interpreter.

## 1. Create the project folder

Open the VS Code terminal using \`Ctrl + \`\` and run:

``` bash
mkdir -p /d/AI_Engineering
cd /d/AI_Engineering
```

If the folder already exists, simply navigate to it:

``` bash
cd /d/AI_Engineering
```

## 2. Check your Python installation

In Git Bash:

``` bash
py -0p
py -3.15 --version
```

If the Python launcher does not recognize `-3.15`, check the Python
executable installed on your machine:

``` bash
python --version
which python
```

## 3. Create the virtual environment

If Python 3.15 is installed and you want to use it:

``` bash
py -3.15 -m venv LeaningAi
```

Alternatively, use the Python version you have installed:

``` bash
python -m venv LeaningAi
```

The environment folder will be created inside your project directory.

## 4. Activate the environment

**For Git Bash (MINGW64):**

``` bash
source LeaningAi/Scripts/activate
```

Your prompt should begin with `(LeaningAi)`.

Other terminals use different commands:

  Terminal      Activation command
  ------------- -------------------------------------
  Git Bash      `source LeaningAi/Scripts/activate`
  PowerShell    `.\LeaningAi\Scripts\Activate.ps1`
  Windows CMD   `LeaningAi\Scripts\activate.bat`

To deactivate the environment:

``` bash
deactivate
```

## 5. Verify the active Python interpreter

``` bash
python --version
which python
python -m pip --version
```

The Python path should point inside `AI_Engineering/LeaningAi`.

## 6. Upgrade packaging tools

``` bash
python -m pip install --upgrade pip setuptools wheel
```

## 7. Create `requirements.txt`

Create a file named `requirements.txt` in the project root and add:

``` text
# Data science
numpy
pandas
matplotlib
seaborn
scipy

# OpenAI and LangChain
openai
langchain
langchain-openai
langchain-ollama

#RAG
unstructured

# Hugging Face
transformers
datasets
huggingface-hub
accelerate

# Vector database
pinecone

# Development utilities
python-dotenv
jupyter
ipykernel
requests
pydantic
```

Install the packages:

``` bash
python -m pip install -r requirements.txt
```

### Optional: PyTorch

PyTorch is commonly used with Hugging Face models. Install it only after
checking that a compatible build is available for your Python version
and hardware.

Use the official selector to choose the correct installation command:

https://pytorch.org/get-started/locally/

For Python versions without compatible PyTorch wheels, use a supported
Python version in a separate virtual environment.

## 8. Verify package imports

Create `test_environment.py`:

``` python
import numpy
import pandas
import matplotlib
import openai
import langchain
import langchain_openai
import transformers
import datasets
import huggingface_hub
import pinecone

print("Core imports successful!")
print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("Matplotlib:", matplotlib.__version__)
print("OpenAI:", openai.__version__)
print("LangChain:", langchain.__version__)
print("Transformers:", transformers.__version__)
```

Run:

``` bash
python test_environment.py
```

If an import fails, read the error carefully. It may indicate that a
package does not yet support your Python version or that an optional
dependency is missing.

## 9. Select the interpreter in VS Code

1.  Open the `AI_Engineering` folder in VS Code.
2.  Press `Ctrl + Shift + P`.
3.  Select **Python: Select Interpreter**.
4.  Choose `LeaningAi/Scripts/python.exe`.
5.  Open a new terminal and activate the environment if needed.

## 10. Suggested project structure

``` text
AI_Engineering/
│
├── LeaningAi/                  # Virtual environment (do not commit)
├── Day01_Python_Revision/
├── Day02_NumPy/
├── Day03_Pandas/
├── Day04_Machine_Learning/
├── Day05_LLM_Fundamentals/
├── Day06_OpenAI/
├── Day07_HuggingFace/
├── Day08_LangChain/
├── Day09_LangGraph/
├── Day10_RAG/
│
├── requirements.txt
├── test_environment.py
└── .gitignore
```

Create `.gitignore` and add:

``` gitignore
LeaningAi/
.venv/
venv/
__pycache__/
.ipynb_checkpoints/
.env
```

## 11. Useful commands

  ------------------------------------------------------------------------------------
  Task                                Command
  ----------------------------------- ------------------------------------------------
  Activate in Git Bash                `source LeaningAi/Scripts/activate`

  Deactivate                          `deactivate`

  Install a package                   `python -m pip install package_name`

  Upgrade a package                   `python -m pip install --upgrade package_name`

  List installed packages             `python -m pip list`

  Save exact installed versions       `python -m pip freeze > requirements-lock.txt`

  Install from requirements           `python -m pip install -r requirements.txt`

  Check dependency conflicts          `python -m pip check`
  ------------------------------------------------------------------------------------

## 12. API keys and secrets

Do not hardcode API keys in Python files or commit them to Git.

Create a local `.env` file:

``` text
OPENAI_API_KEY=your_openai_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

Load values using `python-dotenv`:

``` python
import os
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
```

Keep `.env` in `.gitignore`. Never share API keys in screenshots,
notebooks, source control, or chat messages.

## Notes

-   The environment name is intentionally **`LeaningAi`**, matching the
    requested spelling.
-   The package name is **`matplotlib`**, not `mathplotlib`.
-   OpenAI API billing is separate from a ChatGPT subscription.
    Installing the `openai` package does not provide free API credits.
-   LangChain, Hugging Face, Pinecone and model providers have separate
    services, account requirements and usage limits. Check their current
    documentation and pricing before using hosted services.
