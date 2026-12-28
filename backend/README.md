- Initiate the backend
   - uv init backend --no-package --python 3.14

- Run the project
   - uv run main.py

- Make uv project fastapi project (Installs Pydantic and uvcorn Server)
   - uv add "fastapi[standard]"

- Runs the fastapi server (entry path in toml file) from app folder
   - uv run fastapi dev 

- To run a python file with uv
   - uv run python test_pydantic.py 

- Run the docker compose file
   - docker compose up -d

- Check the container is running
   - docker compose ps

- Stop the docker container
   - docker compose stop

- Start the docker container
    - docker compose start

- psql command line utility for postgresql
   - docker compose exec db psql -u jobtracker_user -d jobtracker_db
- exit psql 
   - Press q
- \l to see all database
- \dt to see all tables
-\q to exit out of database

- Install sqlalchemy
   - uv add "sqlalchemy[asyncio]" asyncpg

- From backend folder call the function to check database url
   - from app.core.config import settings
   - >>> print(settings.database_url)
   - >>> exit

-------------------------------------------
- FASTAPI
  - lsof -nP -iTCP:8000 -sTCP:LISTEN
  - kill -9 44008 47021  
  - fastapi dev main.py 
  - uvicorn main:app --reload


--------------------------------------------
11- Postgresql setup from Docker 
12- Connect with Postgresql from Docker
13- Pydantic Module
14- Pydantic BaseModel
15- .env file database settings 
16- Create the database URL in config.py with .env file and then call in 
17- Create Database Engine (ConnectionPool)
18- Create Session and pass the database engine
19- Depends and Injection concept
20- FastApi connects to database
backend->app->main.py with this line from app.core.config import settings

- uv add alembic  
- uv run alembic init -t async alembic
