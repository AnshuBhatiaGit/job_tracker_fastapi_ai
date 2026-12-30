
# 🦜🔗 FASTAPI


![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Latest-2496ED?logo=docker&logoColor=white)


This repository is my record of learning FastAPI. I followed the ([YouTube Tech With Rathan](https://www.youtube.com/playlist?list=PLZLt4fkyUEkM)) by Rathan Kumar, wrote the code and made notes along the way.

10. [Why PostgreSQL with Docker](#10-why-postgresql-with-docker)
19. [FastAPI Depends Explained](#19-fastapi-depends-explained)

## 10. Why PostgreSQL with Docker
  - With one image of PostgreSQL, you can run one or more PostgreSQL Containers.

**11 - PostgreSQL in Docker Setup**
 - To save user data in the database 
 - Download **PostgreSQL** from Docker image
   - Runs on **5432** port
   - Run **Docker container**
     - `docker compose up -d`
   - To see the **process** are running
     - `docker compose ps`
   - To **stop** the container
     - `docker compose stop`
   - To **start** the container
     - `docker compose start`
       
**12 - Connect with psql**
 - **psql command line utility** for PostgreSQL
   - `docker compose exec db psql -U <username> -d <database_name>`
 - **psql** commands
   - \l to see all database
   - \dt to see all tables
   - \q to exit out of database

**13 - Pydantic Introduction**
  - Pydantic is a Python library used for data validation, data parsing, and enforcing data types.

**14 - Pydantic BaseModel**
   ```python
   class Product(BaseModel):
   product_name : str
   price : int
   in_stock: bool = True
   ```
 
 **15 - .env file**
   - **PostgreSQL** -  User name, password,db, host, port, Secret_key

 **16 - Database url**
   - **SQLAlchemy** is a Python library (ORM) that allows FastAPI to communicate with a database using Python classes and objects instead of writing SQL queries manually. ORM stands for Object Relational Mapper.
   - Acts as a bridge between FastAPI and database.
   - To install **sqlalchemy**
     - ` uv add "sqlalchemy[asyncio]" asyncpg `
   - To connect to **database**, **sqlalchemy** needs database url in this form
      - dialect+driver://username:password@host:port/database
      - To test a function
         - `uv run python `
         - ` >>> from app.core.settings import settings`
         - ` >>> print(settings.database_url)`

**17 - Create the Async Engine**
   - To make database connection faster, the engine manages our database connections
   - Engine will keep the connection open, new request will borrow the connection
   - Engine acts as a manager responsible for database connectivity.
     - The engine is responsible for:
       - Managing database connections.
       - Maintaining a connection pool.
       - Providing connections when queries need to run.
       - Returning connections to the pool when they are no longer needed.
   - **create_async_engine** -	Creates an asynchronous database engine
     
**18 - Create the Session Factory**
   - **async_sessionmaker** - Creates a factory that produces database sessions
      - Because you may have hundreds of API requests coming into your FastAPI application.
      - Each request needs its own database session.
      - Instead of manually creating sessions every time, you create a session factory.
        <img width="1312" height="532" alt="image" src="https://github.com/user-attachments/assets/a2305f80-3967-48df-a32c-c002c31dc200" />
   ```python
   async def get_db():
    - async with SessionLocal() as session:
        - yield session # yield provides the session to the caller and pauses execution.
   ```
   
## 19. FastAPI Depends Explained
   - **Depends()** is useful whenever multiple endpoints need the same functionality or resource.
   - In **FastAPI**, **Depends()** is used for **Dependency Injection**. It allows you to reuse common functionality across multiple API endpoints without repeating code.

     **Examples:**
     - Database connections
     - Pagination parameters
     - Logging
     - Configuration settings
     - User permissions
     - Reusable filtering logic
     The important thing is that FastAPI calls the dependency function and injects its result into your endpoint.

     **Example**
    - **Dependency**: time is dependency
    - **Injection**: FastAPI is providing the dependency to a function
    
     ```python
     async def get_time():
         return datetime.now().strftime("%H:%M:%S")
     
     # Demo routes , only for learning Depends
     @app.get("/time")
     async def show_time(now: Annotated[str, Depends(get_time)]):
         # Get the current time as texxt, like 14:35:20
         return {"time":now}
     
     @ app.get("/greeting")
     async def greeting(now: Annotated[str, Depends(get_time)]):
         # The same line, copied again
         return {"message": f"Hello, it is {now}"}
      ```
**20 - Database Health Check**
- AsyncSession is a function that is used as a type of a db
```python
from sqlalchemy.ext.asyncio import AsyncSession
@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status" : "ok", "database":"ok"}
```

**21 - Push Project to GitHub**
___
**Commands**
- **Initiate the backend with uv command**
   - `uv init backend --no-package --python 3.14`

- **Run the project**
   - `uv run main.py`

- **Create uv project fastapi project (Installs Pydantic and uvcorn Server)**
   - `uv add "fastapi[standard]"`

- **Runs the fastapi server (entry path in pyproject.toml file) from app folder**
   - `uv run fastapi dev `
________
| FOLDER | SUBFOLDER | FILES | METHODS| PURPOSE | 
|-----------|--------------|---------------|--------------|---------|
| **backend**  ||  |  |Main Project Folder |
|**backend** || pyproject.toml| | Define the entry point <br>`[tool.fastapi]` <br> `entrypoint = "app.main:app"` <br> Similar to requirements.txt   |
|**backend**| |compose.yaml| | PostgreSQL Image Settings(Image, ports = 5432, volumes etc.)|
|**backend**| |.env| | PostgreSQL User name, password,db, host, port, Secret_key|
| **backend** | **app** | `__init__.py `|  | To make it a package|
|   ||  main.py| `home()` <br> `health()`|Endpoints |
| **backend** | **app**-->**core** | `__init__.py `|  | To make it a package|
|   ||  config.py|class Settings <br> `database_url` <br>`settings = Settings()  ` |Makes PostgreSQL settings pydantic<br> Creates database url <br> To import settings in other class |
| **backend** | **app**-->**db** | `__init__.py `|  | To make it a package|
|   ||  session.py| get_db()| Gets database connection|



