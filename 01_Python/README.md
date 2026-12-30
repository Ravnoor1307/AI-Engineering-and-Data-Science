# Python Learning Workspace

A structured Python learning workspace organised **from basic to advanced** with **no duplicate topics**
and **no subfolders inside the stage folders**. The folders follow the covered topic list and contain the
existing notebooks copied flat into the matching stage folders, plus a `README.md` and `notes.md` per stage.

**Location:** `01_Python/Python_Workspace/`

## Stage map

| Stage folder | Focus | Notebooks / Start here |
|---|---|---|
| [`01_Python_Fundamentals`](./01_Python_Fundamentals/README.md) | Python Fundamentals | `01_Python_Fundamentals_&_Operators_If_else_Loops.ipynb`, `02_Tasks.ipynb` |
| [`02_Data_Structures`](./02_Data_Structures/README.md) | Data Structures & Complexity | `03_Python_Data_Structures.ipynb`, `04_Tasks.ipynb`, `05_Time_Complexity.ipynb`, `08_Arrays_Practice_Questions.ipynb` |
| [`03_Functions_and_Scope`](./03_Functions_and_Scope/README.md) | Functions, Scope & Recursion | `06_Functions_&_PEP_&_Code_Styling.ipynb`, `07_Tasks.ipynb`, `13_Recursion.ipynb` |
| [`04_Object_Oriented_Python`](./04_Object_Oriented_Python/README.md) | Object-Oriented Python | `09_OOPs.ipynb`, `10_Tasks.ipynb` |
| [`05_Modules_Packages_and_Environments`](./05_Modules_Packages_and_Environments/README.md) | Modules, Packages & Environments | README.md, notes.md (notebooks coming) |
| [`06_Exceptions_and_File_Handling`](./06_Exceptions_and_File_Handling/README.md) | Exceptions, File Handling & Serialization | `12_File_Handling_&_Exception_Handling_Merged.ipynb` |
| [`07_Iterators_Generators_and_Comprehensions`](./07_Iterators_Generators_and_Comprehensions/README.md) | Iterators, Generators & Itertools | `15_Iterators_&_Generators.ipynb`, `16_Itertools_in_Python.ipynb` |
| [`08_Advanced_Python`](./08_Advanced_Python/README.md) | Advanced Python | `11_Enumerate_&_Typed_Dict_&_Enums_&_NamedTuples.ipynb` |
| [`09_Testing_and_Debugging`](./09_Testing_and_Debugging/README.md) | Testing & Debugging | README.md, notes.md (notebooks coming) |
| [`10_Standard_Library_and_Third_Party`](./10_Standard_Library_and_Third_Party/README.md) | Standard Library & Third-Party Modules | `14_Collection_Module.ipynb` |
| [`11_Projects`](./11_Projects/README.md) | Mini Projects | README.md, notes.md (notebooks coming) |

## Suggested study order

`01_Python_Fundamentals` -> `02_Data_Structures` -> `03_Functions_and_Scope` -> `04_Object_Oriented_Python`
-> `05_Modules_Packages_and_Environments` -> `06_Exceptions_and_File_Handling`
-> `07_Iterators_Generators_and_Comprehensions` -> `08_Advanced_Python`
-> `09_Testing_and_Debugging` -> `10_Standard_Library_and_Third_Party` -> `11_Projects`

Study one stage at a time: read the stage `README.md`, work through its notebooks, then fill in
`notes.md` and solve the practice/tasks notebooks before moving on.

## Folder conventions

- One numbered folder per stage; **no subfolders** inside stage folders (notebooks, `README.md`, `notes.md` live flat).
- Each stage folder has:
  - `README.md` - definition, why it matters, topics, learning outcomes, prerequisites, notebooks, practice pointers
  - `notes.md` - revision notes template (key concepts, snippets, common mistakes, questions to revisit)
- Each notebook appears **exactly once** in the workspace.

## Notebooks included (16)

| Stage folder | Notebooks |
|---|---|
| `01_Python_Fundamentals` | `01_Python_Fundamentals_&_Operators_If_else_Loops.ipynb`, `02_Tasks.ipynb` |
| `02_Data_Structures` | `03_Python_Data_Structures.ipynb`, `04_Tasks.ipynb`, `05_Time_Complexity.ipynb`, `08_Arrays_Practice_Questions.ipynb` |
| `03_Functions_and_Scope` | `06_Functions_&_PEP_&_Code_Styling.ipynb`, `07_Tasks.ipynb`, `13_Recursion.ipynb` |
| `04_Object_Oriented_Python` | `09_OOPs.ipynb`, `10_Tasks.ipynb` |
| `05_Modules_Packages_and_Environments` | - |
| `06_Exceptions_and_File_Handling` | `12_File_Handling_&_Exception_Handling_Merged.ipynb` |
| `07_Iterators_Generators_and_Comprehensions` | `15_Iterators_&_Generators.ipynb`, `16_Itertools_in_Python.ipynb` |
| `08_Advanced_Python` | `11_Enumerate_&_Typed_Dict_&_Enums_&_NamedTuples.ipynb` |
| `09_Testing_and_Debugging` | - |
| `10_Standard_Library_and_Third_Party` | `14_Collection_Module.ipynb` |
| `11_Projects` | - |

## How to run Python files

```bash
python path/to/script.py
```

For notebooks, open them in Jupyter Notebook / JupyterLab / VS Code and run cells top-to-bottom.

## Create and use a virtual environment

```bash
# create once at workspace root
python -m venv .venv

# activate (Windows PowerShell)
.venv\Scripts\Activate.ps1
# activate (Windows CMD)
.venv\Scripts\activate.bat
# activate (macOS / Linux)
source .venv/bin/activate

# install packages (if a requirements.txt exists)
pip install -r requirements.txt

# leave the environment
deactivate
```

> Tip: always activate the virtual environment before installing packages or running project code.

## Notes

- Notebooks were copied from the committed `01_Python` versions into this workspace; the originals were not modified.
- Keep new notebooks/scripts directly in the matching stage folder (no subfolders).
