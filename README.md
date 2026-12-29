**FASTAPI**

- **Initiate the backend**
   - uv init backend --no-package --python 3.14

- **Run the project**
   - uv run main.py

- **Make uv project fastapi project (Installs Pydantic and uvcorn Server)**
   - uv add "fastapi[standard]"

- **Runs the fastapi server (entry path in pyproject.toml file) from app folder**
   - uv run fastapi dev 

| FOLDER | SUBFOLDER | FILES | METHODS | PURPOSE | 
|-----------|--------------|---------|--------------|---------|
| **backend**  ||  |  |Main Project Folder |
|**backend** || pyproject.toml| | Define the entry point <br>`[tool.fastapi]` <br> `entrypoint = "app.main:app"`    |
| **backend** | **app** | `__init__.py `|  | To make it a package|
|   ||  main.py| `home()` <br> `health()`|Endpoints |
