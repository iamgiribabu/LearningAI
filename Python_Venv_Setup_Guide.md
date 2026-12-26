# Python Virtual Environment Setup Guide

Project: `D:\AI_Engineering`\
Virtual environment: `LeaningAi`\
Shell: Windows PowerShell\
Python target: **3.15.2**

This guide covers creating, activating, maintaining, and safely deleting
the project virtual environment. It also explains how to install all
project dependencies in one command instead of installing packages one
at a time.

> **Important:** Python 3.15 is a very new Python release. Not every
> AI/ML package may provide a compatible Windows wheel yet. If an
> installation fails while building a package, first identify which
> dependency requires it; do not assume that installing C++ Build Tools
> will solve every compatibility issue. Keep Python 3.15 as the target
> unless a required package explicitly does not support it.

------------------------------------------------------------------------

## 1. Open PowerShell and move to the project folder

``` powershell
cd D:\AI_Engineering
```

If the folder does not exist yet:

``` powershell
New-Item -ItemType Directory -Path D:\AI_Engineering -Force
cd D:\AI_Engineering
```

## 2. Check that Python 3.15 is installed

Use the Python launcher:

``` powershell
py --list
py -3.15 --version
```

Expected version:

``` text
Python 3.15.2
```

If `py -3.15` cannot find Python, check your Python installation before
continuing. The `py` launcher is preferable to relying on the Windows
`python` command when PATH or Microsoft Store aliases are misconfigured.

## 3. Create the virtual environment

Run this from `D:\AI_Engineering`:

``` powershell
py -3.15 -m venv LeaningAi
```

This creates the environment at:

``` text
D:\AI_Engineering\LeaningAi
```

A virtual environment keeps this project's Python packages separate from
packages installed globally or in other projects.

## 4. Activate the environment

``` powershell
.\LeaningAi\Scripts\Activate.ps1
```

Your PowerShell prompt should begin with something similar to:

``` text
(LeaningAi) PS D:\AI_Engineering>
```

Confirm the interpreter:

``` powershell
python --version
python -c "import sys; print(sys.executable)"
```

The executable should be:

``` text
D:\AI_Engineering\LeaningAi\Scripts\python.exe
```

### If PowerShell blocks activation

If PowerShell reports that script execution is disabled, use this for
the current PowerShell session:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\LeaningAi\Scripts\Activate.ps1
```

This changes the policy only for the current PowerShell process.

## 5. Upgrade the packaging tools

With `(LeaningAi)` active:

``` powershell
python -m pip install --upgrade pip setuptools wheel
```

Using `python -m pip` helps ensure pip belongs to the currently selected
Python interpreter.

------------------------------------------------------------------------

## 6. Install all packages in one go

Instead of running a separate install command for every package,
maintain a dependency file named **`requirements.txt`** in the project
root.

### Step 1 --- Create `requirements.txt`

Create this file at:

``` text
D:\AI_Engineering\requirements.txt
```

A practical starter list for the current learning work is:

``` text
# Core LangChain components
langgraph
langchain
langchain-core
langchain-huggingface
langchain-ollama
langchain-community
langchain-groq

# Hugging Face / Transformers
huggingface-hub
transformers

# Vector Db
Pinecone

# OpenAI integration (only needed when using OpenAI through LangChain)
langchain-openai

# Core API & Web Framework
fastapi
uvicorn[standard]
python-dotenv
requests
numpy

# Gemini Embeddings
google-generativeai
langchain-google-genai
sentence-transformers

# Common development and notebook tools
ipykernel
jupyter
ipywidgets
mypy-extensions
numexpr
pypdf
mcp
pywin32
nest_asyncio
```

**Choose only the integrations you use:**\
- Keep `langchain-ollama` if you use Ollama. - Keep
`langchain-huggingface` and `transformers` if you are experimenting with
Hugging Face pipelines. - Keep `langchain-openai` if you use
`ChatOpenAI`. - You do not need every provider integration for every
exercise. Removing unused integrations can reduce dependency conflicts.

This starter file intentionally does **not** include optional `[full]`
extras or PyTorch. Those can introduce large or platform-sensitive
dependencies. Install PyTorch separately only when you need local
Transformers inference and after checking Python 3.15 compatibility.

### Step 2 --- Install everything from the file

Activate `LeaningAi`, move to the project root, and run:

``` powershell
python -m pip install -r requirements.txt
```

Pip reads the file and installs the listed packages and their
dependencies in one operation.

### Step 3 --- Check the installation

``` powershell
python -m pip check
python -m pip list
```

`pip check` reports missing or incompatible package dependencies.

### Step 4 --- Save the exact working package versions

Once your environment is working:

``` powershell
python -m pip freeze > requirements-lock.txt
```

-   `requirements.txt` is your intentionally maintained list of direct
    dependencies.
-   `requirements-lock.txt` records the installed versions, including
    transitive dependencies, so you can reproduce that environment more
    closely.

To recreate from the lock file later:

``` powershell
python -m pip install -r requirements-lock.txt
```

Because Python 3.15 support is still evolving across the AI ecosystem, a
lock file created on one machine should still be checked on the target
machine.

### Adding a new package later

1.  Add its package name to `requirements.txt`.
2.  Install/update the environment:

``` powershell
python -m pip install -r requirements.txt
```

3.  After confirming everything works, refresh the lock file:

``` powershell
python -m pip freeze > requirements-lock.txt
```

You can also install a package immediately:

``` powershell
python -m pip install package-name
```

Then add that package to `requirements.txt` so the project dependency
list stays up to date.

------------------------------------------------------------------------

## 7. Connect the environment to VS Code and Jupyter

Install the Jupyter kernel package inside the active environment:

``` powershell
python -m pip install ipykernel
```

Register the environment as a Jupyter kernel:

``` powershell
python -m ipykernel install --user --name LeaningAi --display-name "Python (LeaningAi)"
```

In VS Code:

1.  Open the project folder `D:\AI_Engineering`.
2.  Open your `.ipynb` notebook.
3.  Select **Select Kernel** in the notebook's top-right corner.
4.  Choose **Python (LeaningAi)**.
5.  Restart the notebook kernel if it was already running.

Inside a notebook, verify that the kernel is using the right
interpreter:

``` python
import sys
print(sys.executable)
```

Expected:

``` text
D:\AI_Engineering\LeaningAi\Scripts\python.exe
```

### Installing packages from a notebook

Use the notebook's active kernel to install packages:

``` python
%pip install package-name
```

For multiple packages:

``` python
%pip install package-one package-two package-three
```

Prefer `%pip` over `!pip` in notebooks because `%pip` targets the active
notebook kernel's Python environment.

------------------------------------------------------------------------

## 8. Deactivate the environment

When you finish working:

``` powershell
deactivate
```

This exits the virtual environment in the current terminal. It does not
delete the environment or uninstall packages.

------------------------------------------------------------------------

## 9. Safely delete and recreate the virtual environment

Sometimes a virtual environment becomes corrupted, or Windows refuses to
delete it because Python files are still in use.

### Why deletion can fail

A running Python process may still be using the virtual environment and
locking `python.exe` or loaded `.pyd` files. If the locked files belong
to `zmq`, `tornado`, or `debugpy`, a Jupyter kernel or VS Code
session/debugger may be using `LeaningAi`.

### Step 1 --- Stop only Python processes running from `LeaningAi`

In PowerShell:

``` powershell
Get-Process python* -ErrorAction SilentlyContinue |
    Where-Object { $_.Path -and $_.Path -like "*LeaningAi*" } |
    Stop-Process -Force
```

This filters Python processes by executable path so it targets processes
running from this environment.

> **Caution:** `Stop-Process -Force` terminates the matching processes
> immediately. Unsaved notebook output or running Python work may be
> lost. Save your work first.

If you have confirmed that no other Python work needs to remain running,
a broader command is possible:

``` powershell
Stop-Process -Name python* -Force
```

Use the broader command carefully: it can stop unrelated Python scripts
and notebook kernels.

### Step 2 --- Close VS Code and Jupyter if files remain locked

VS Code extensions can restart a kernel or language server after a
process is stopped.

1.  Save your notebooks and files.
2.  Shut down the Jupyter kernel.
3.  Close VS Code completely.
4.  Close other terminals or tools that may be using this environment.
5.  Open a new, standalone PowerShell window.

### Step 3 --- Deactivate the environment if this terminal has it active

If the prompt starts with `(LeaningAi)`, run:

``` powershell
deactivate
```

### Step 4 --- Delete the environment folder

``` powershell
Remove-Item -Recurse -Force D:\AI_Engineering\LeaningAi
```

If PowerShell still reports **Access denied**, check Task Manager for
remaining Python/VS Code processes and ensure no terminal or notebook is
using the environment. Restarting Windows is a last resort if a process
handle remains locked.

### Step 5 --- Recreate the environment

``` powershell
cd D:\AI_Engineering
py -3.15 -m venv LeaningAi
.\LeaningAi\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

Then re-register the Jupyter kernel if needed:

``` powershell
python -m ipykernel install --user --name LeaningAi --display-name "Python (LeaningAi)"
```

------------------------------------------------------------------------

## 10. Common troubleshooting commands

Run these while the environment is activated:

  -------------------------------------------------------------------------------------
  Purpose                             Command
  ----------------------------------- -------------------------------------------------
  Check Python version                `python --version`

  Check active interpreter            `python -c "import sys; print(sys.executable)"`

  Check pip version                   `python -m pip --version`

  List installed packages             `python -m pip list`

  Check dependency problems           `python -m pip check`

  Show package details                `python -m pip show package-name`

  Install all requirements            `python -m pip install -r requirements.txt`

  Save installed versions             `python -m pip freeze > requirements-lock.txt`
  -------------------------------------------------------------------------------------

### `ModuleNotFoundError`

Example:

``` text
ModuleNotFoundError: No module named 'requests'
```

Possible cause: the package is not installed in the interpreter running
your code.

Check the interpreter first:

``` powershell
python -c "import sys; print(sys.executable)"
python -m pip show requests
```

Then install it into the active environment:

``` powershell
python -m pip install requests
```

For a notebook, use:

``` python
%pip install requests
```

### `pip list` or pip reports missing package metadata

If pip reports errors such as:

``` text
No package metadata was found
```

the environment may have incomplete or corrupted package metadata. If
ordinary repair does not work, recreate the virtual environment using
Section 9, then reinstall from `requirements.txt`.

### A package fails while building a wheel

Do not immediately install every build tool or repeatedly retry. First:

1.  Read the package name in the error.
2.  Check which dependency is pulling it in.
3.  Check whether that package publishes a wheel compatible with Windows
    and Python 3.15.
4.  Remove unnecessary optional extras if they caused the dependency to
    be included.
5.  If the required package genuinely does not support Python 3.15 yet,
    decide whether to wait, use an alternative package, or create a
    separate environment with a Python version that the package
    officially supports.

Do not change the project's Python version silently; make that a
deliberate compatibility decision.

------------------------------------------------------------------------

## 11. Recommended project structure

``` text
D:\AI_Engineering
│
├── LeaningAi\                 # Virtual environment (do not commit)
├── notebooks\                 # Jupyter notebooks
├── src\                       # Reusable Python source code
├── data\                      # Datasets (avoid committing sensitive/large data)
├── .env                       # Local secrets (do not commit)
├── .gitignore
├── requirements.txt           # Direct project dependencies
├── requirements-lock.txt      # Exact installed package versions
└── README.md
```

Suggested `.gitignore` entries:

``` gitignore
# Virtual environments
LeaningAi/
.venv/
venv/

# Python generated files
__pycache__/
*.py[cod]

# Jupyter checkpoints
.ipynb_checkpoints/

# Secrets and local environment settings
.env

# Local data and model files (adjust if these should be versioned)
data/
*.safetensors
*.gguf
```

------------------------------------------------------------------------

## 12. Quick setup checklist

For a fresh setup, the essential commands are:

``` powershell
cd D:\AI_Engineering
py -3.15 -m venv LeaningAi
.\LeaningAi\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
python -m ipykernel install --user --name LeaningAi --display-name "Python (LeaningAi)"
```

For everyday use, activate the environment before running Python:

``` powershell
cd D:\AI_Engineering
.\LeaningAi\Scripts\Activate.ps1
```

When you add or remove dependencies, update `requirements.txt` and
refresh `requirements-lock.txt` after confirming the environment works.
