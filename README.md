# FASTAPI
  **10 - Why PostgreSQL with Docker**
  - With one image of PostgreSQL, you can run one or more PostgreSQL Containers. 
  **11 - PostgreSQL in Docker Setup**
   - To save user data in the database 
   - Download PostgreSQL from Docker image 
___
**Commands**
- **Initiate the backend with uv command**
   - uv init backend --no-package --python 3.14

- **Run the project**
   - uv run main.py

- **Create uv project fastapi project (Installs Pydantic and uvcorn Server)**
   - uv add "fastapi[standard]"

- **Runs the fastapi server (entry path in pyproject.toml file) from app folder**
   - uv run fastapi dev 
___
| FOLDER | SUBFOLDER | FILES | METHODS | PURPOSE | 
|-----------|--------------|---------|--------------|---------|
| **backend**  ||  |  |Main Project Folder |
|**backend** || pyproject.toml| | Define the entry point <br>`[tool.fastapi]` <br> `entrypoint = "app.main:app"`    |
| **backend** | **app** | `__init__.py `|  | To make it a package|
|   ||  main.py| `home()` <br> `health()`|Endpoints |
