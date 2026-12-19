
# --- PAGE 1 ---
VybeSchool · Cohort 3 · Project 1
LibraryDesk 
Backend with FastAPI
Project 1 of 2 · every line typed by hand · uv · Neon Postgres · Render
  uv FastAPI Pydantic SQLAlchemy Neon Postgres JWT auth Alembic pytest
  Render

# --- PAGE 2 ---
Plan
Four days, eleven parts
  Day Parts At the end of the day you have
  Day 1 1 uv setup · 2 Neon and models · 3 Pydantic schemas A running API connected to Neon with 3 tables
  Day 2 4 Books API · 5 Auth and roles Signup, login with JWT, librarian-only book 
                                                                                                  management
  Day 3 6 Loans · 7 Migrations · 8 Tests Borrow and return rules, Alembic, 22 automated 
                                                                                                  tests
  Day 4 9 Frontend · 10 Deploy · 11 Wrap-up A live app on Render that anyone can open
VybeSchool · LibraryDesk

# --- PAGE 3 ---
The product
What we are building
   1 LibraryDesk is the backend of a small college library.
   2 Librarians add books. Students sign up, search, borrow and return them.
   3 The server enforces the rules: limits, due dates, fines, who is allowed to do what.
   4 A tiny HTML page talks to the API, so students can see their work in a browser.
   5 Everything runs on free tiers: Neon for the database, Render for hosting.
VybeSchool · LibraryDesk

# --- PAGE 4 ---
The product
Who can do what
  Action Visitor Member Librarian
  Browse and search books Yes Yes Yes
  Borrow a book No Yes Yes
  See my loans, return my loan No Yes Yes
  Add, edit and delete books No No Yes
  See all loans and overdue loans No No Yes
  Return anyone's loan No No Yes
VybeSchool · LibraryDesk

# --- PAGE 5 ---
The product
Business rules the server must enforce
  Rule What the API does
  A book with no copies left cannot be borrowed 409 No copies available
  A member can hold at most 3 books at a time 400 Borrow limit reached (3 books)
  The same book cannot be borrowed twice at once 409 You already have this book
  A loan lasts 14 days due_on = today + 14 days
  Late return fine is Rs 5 per day fine = late days x 5
  Only the owner or a librarian can return a loan 403 This is not your loan
  A loan cannot be returned twice 409 Already returned
  A book with loan history cannot be deleted 409 Book has loan history
VybeSchool · LibraryDesk

# --- PAGE 6 ---
The API
Endpoints, part 1: system, auth and books
  Method Path Who What it does
  GET /health Anyone Is the server alive
  POST /auth/signup Anyone Create a member account (201)
  POST /auth/login Anyone Email and password in, token out
  GET /auth/me Logged in Who am I
  GET /books Anyone List, search, filter, paginate
  GET /books/{id} Anyone One book, or 404
  POST /books Librarian Add a book (201)
  PATCH /books/{id} Librarian Change title or author
  DELETE /books/{id} Librarian Remove a book (204)
VybeSchool · LibraryDesk

# --- PAGE 7 ---
The API
Endpoints, part 2: loans
  Method Path Who What it does
  POST /books/{id}/borrow Logged in Borrow a book (201)
  POST /loans/{id}/return Owner or librarian Return it, calculate the fine
  GET /loans/me Logged in My loans, newest first
  GET /loans Librarian All loans, filter overdue=true
VybeSchool · LibraryDesk

# --- PAGE 8 ---
The data
Three tables
   users books loans
   id (primary key)  id (primary key)  id (primary key) 
   name  title  user_id -> users.id 
   email (unique)  author  book_id -> books.id 
   hashed_password  isbn (unique)  borrowed_on 
   role member | librarian copies_total  due_on 
                                                            copies_available returned_on (empty = still out) 
                                                                                                                    fine
VybeSchool · LibraryDesk

# --- PAGE 9 ---
The tools
Tech stack and where each piece comes from
  Tool Used for Cohort day
  uv Project, virtual environment, dependencies D1
  FastAPI Routes, automatic docs, dependencies D12, D14
  Pydantic Validating requests and shaping responses D13
  SQLAlchemy Talking to the database from Python D17
  Neon Postgres Free cloud database D16
  PyJWT and pwdlib Login tokens and password hashing D21, D22
  Alembic Database migrations D18
  pytest Automated tests D8, D24
  HTML, CSS, JS A small frontend (not a cohort topic) -
  Render Free hosting (beyond the cohort) -
VybeSchool · LibraryDesk

# --- PAGE 10 ---
The map
Cohort days D1 to D12 in this project
  Day Topic Where it shows up in LibraryDesk
  D1 Setup and syntax uv project, .venv, running the code
  D2 Functions hash_password, calculate_fine, small helpers
  D3 Data structures Seed list of books, dictionaries from model_dump
  D4 OOP Models are classes that inherit Base
  D5 Modules and errors The app package, imports, HTTPException
  D6 Files and JSON .env settings file, JSON responses
  D7 Decorators and typing @router.get, Mapped[int] type hints
  D8 pytest testing The tests folder
  D9 Git and quality Commit after every part, logging
  D10 Async basics Why our routes are plain def, not async def
  D11 HTTP and REST Methods, status codes, endpoint design
  D12 FastAPI basics Routes, path and query parameters
VybeSchool · LibraryDesk

# --- PAGE 11 ---
The map
Cohort days D13 to D25 in this project
  Day Topic Where it shows up in LibraryDesk
  D13 Pydantic schemas.py: validation and response models
  D14 Dependencies get_db, get_current_user, require_librarian
  D15 CRUD project Books: create, read, update, delete
  D16 SQL and Postgres Neon database, tables, keys, constraints
  D17 SQLAlchemy models.py, select(), sessions, relationships
  D18 Migrations Alembic: create tables, add a column
  D19 Transactions and indexes Borrow and return commit together, row lock, index=True
  D20 Redis and NoSQL Not used. Stretch goal: cache the book list
  D21 Auth and JWT Signup, login, token, /auth/me
  D22 RBAC and security Librarian role, Argon2 hashing, secrets in .env
  D23 Clean architecture Routers call services, services use models
  D24 API testing TestClient tests for every rule
  D25 Background jobs Not used. Stretch goal: overdue reminders
VybeSchool · LibraryDesk

# --- PAGE 12 ---
Scope
What is out of scope
   1 Week 6 of the cohort: Docker, Compose, CI/CD and cloud deployment pipelines.
   2 Redis, background jobs and async code. They are stretch goals only.
   3 A fancy frontend. It is plain HTML, CSS and a little JavaScript.
   4 We still put the app online: Render runs one plain command, no Docker.
   5 Everything stays on free tiers, with no credit card in our plan.
VybeSchool · LibraryDesk

# --- PAGE 13 ---
Free tier
The free-tier plan (checked 12 December 2026)
  Service Free limits we rely on What to tell students
  Neon Postgres 1 GB storage per project, 100 compute hours a month,  The first request after a pause is a little 
                                   suspends after 5 minutes idle slow
  Render web service 750 free hours a month, sleeps after 15 minutes idle, takes  Never store data in a file on Render
                                   about a minute to wake, local files are wiped on restart
  GitHub Free repositories Render deploys straight from the repo
VybeSchool · LibraryDesk

# --- PAGE 14 ---
              Final folder structure
                                                                                                                                                             Cohort D23
Setup
   librarydesk/ 
   |-- app/ 
   | |-- main.py create the app, include routers 
   | |-- config.py settings from .env 
   | |-- database.py engine, session, Base 
   | |-- models.py User, Book, Loan tables 
   | |-- schemas.py Pydantic request and response shapes 
   | |-- security.py password hashing and JWT 
   | |-- deps.py get_db, get_current_user, require_librarian 
   | |-- seed.py first librarian and sample books 
   | |-- routers/ 
   | | |-- auth.py books.py loans.py 
   | `-- services/ 
   | `-- loan_service.py borrow and return rules 
   |-- migrations/ Alembic 
   |-- static/ index.html login.html loans.html css/ js/ 
   |-- tests/ conftest.py test_auth.py test_books.py test_loans.py 
   |-- .env secrets (never in Git) 
   |-- pyproject.toml dependencies (uv) 
   `-- uv.lock
  Routers handle HTTP only. Services hold the business rules. Models describe the tables.
   VybeSchool · LibraryDesk

# --- PAGE 15 ---
How we work
Rules for the next days
   1 Type every file yourself. Do not paste. Typing is how it sticks.
   2 After each part we run it and see it work before moving on.
   3 Commit to Git after every part with a clear message.
   4 A cohort checkpoint slide closes each part: which day it came from.
   5 Questions go on the parking lot. We answer them at the end of the day.
VybeSchool · LibraryDesk

# --- PAGE 16 ---
Part 1 · Day 1
Project setup with uv
uv, virtual environment, dependencies, first endpoint, first commit

# --- PAGE 17 ---
Part 1 · Setup
Why uv
  Task The old way With uv
  Create a virtual environment python -m venv .venv, then activate it Automatic. uv makes .venv for you
  Install a package pip install fastapi uv add fastapi
  Remember the packages pip freeze > requirements.txt pyproject.toml and uv.lock update by themselves
  Run a command Activate the venv, then run uv run <command>
  Pin the Python version Install and check by hand .python-version file
VybeSchool · LibraryDesk

# --- PAGE 18 ---
                            Install uv
                                                                                                                                                               Cohort D1
Part 1 · Setup
   # macOS or Linux 
   curl -LsSf https://astral.sh/uv/install.sh | sh 
   # Windows (PowerShell) 
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex" 
   # check it worked (open a NEW terminal first) 
   uv --version
  Install once per computer. Open a new terminal afterwards so the  No uv? pip install uv also works.
                                                            command is found.
   VybeSchool · LibraryDesk

# --- PAGE 19 ---
                            Create the project
                                                                                                                                                               Cohort D1
Part 1 · Setup
                                                                                                                   uv init creates the folder and starter files.
   uv init librarydesk 
   cd librarydesk 
   ls -a It also runs git init for us.
                                                                                                                   Windows: use dir instead of ls -a.
   VybeSchool · LibraryDesk

# --- PAGE 20 ---
                            What uv init created
                                                                                                                                                         Cohort D1 · D9
Part 1 · Setup
                                                                                                                   pyproject.toml is the most important file.
   .git/ Git history (already started) 
   .gitignore files Git must not track 
   .python-version which Python this project uses  We delete main.py shortly, our code goes in 
   README.md project description  an app folder.
   main.py a hello world we will delete 
   pyproject.toml the project file: name and dependencies
   VybeSchool · LibraryDesk

# --- PAGE 21 ---
                            pyproject.toml, as uv creates it
                                                                                                                                                               Cohort D1
Part 1 · Setup
                                                                                                                   dependencies is empty for now.
   [project] 
   name = "librarydesk" 
   version = "0.1.0"  requires-python follows the Python on 
   description = "Add your description here"  your computer.
   readme = "README.md" 
   requires-python = ">=3.13" 
                                                                                                                   Change the description to a real sentence.
   dependencies = []
   VybeSchool · LibraryDesk

# --- PAGE 22 ---
                            Add the dependencies
                                                                                                                                                               Cohort D1
Part 1 · Setup
   uv add "fastapi[standard]" sqlalchemy "psycopg[binary]" pydantic-settings pyjwt "pwdlib[argon2]"
  uv creates .venv and uv.lock on the  Quotes stop the terminal reading [ ] as  Later we add alembic and pytest.
  first add. a pattern.
   VybeSchool · LibraryDesk

# --- PAGE 23 ---
Part 1 · Setup
What each package is for
  Package Why we need it
  fastapi[standard] FastAPI itself plus uvicorn, the dev server, and form and email support
  sqlalchemy Python objects for database tables and queries (D17)
  psycopg[binary] The driver that lets SQLAlchemy talk to Postgres on Neon
  pydantic-settings Reads settings from .env into a typed class (D6)
  pyjwt Creates and checks login tokens (D21)
  pwdlib[argon2] Hashes passwords with Argon2 (D22)
VybeSchool · LibraryDesk

# --- PAGE 24 ---
                            pyproject.toml after the adds
                                                                                                                                                               Cohort D1
Part 1 · Setup
                                                                                                                   uv fills in the version numbers.
   [project] 
   name = "librarydesk" 
   version = "0.1.0"  Yours will be newer than these. Do not type 
   description = "Library lending API built with FastAPI"  them, uv wrote them.
   readme = "README.md" 
   requires-python = ">=3.13" 
   dependencies = [ 
       "fastapi[standard]>=0.1xx", 
       "sqlalchemy>=2.0", 
       "psycopg[binary]>=3.2", 
       "pydantic-settings>=2.x", 
       "pyjwt>=2.x", 
       "pwdlib[argon2]>=0.2", 
   ]
   VybeSchool · LibraryDesk

# --- PAGE 25 ---
                            Create the folders
                                                                                                                                                              Cohort D5
Part 1 · Setup
   # macOS / Linux 
   rm main.py 
   mkdir -p app/routers app/services tests static/css static/js 
   touch app/__init__.py app/routers/__init__.py app/services/__init__.py tests/__init__.py 
   # Windows PowerShell 
   del main.py 
   mkdir app\routers, app\services, tests, static\css, static\js 
   ni app\__init__.py, app\routers\__init__.py, app\services\__init__.py, tests\__init__.py
  __init__.py makes a folder a Python  The files stay empty. VS Code: you can also use New File and 
  package (D5). New Folder.
   VybeSchool · LibraryDesk

# --- PAGE 26 ---
                            .gitignore: add these lines at the bottom
                                                                                                                                                              Cohort D9
Part 1 · Setup
                                                                                                                   uv already ignores .venv and __pycache__.
   # our additions 
   .env 
   library.db  .env will hold secrets. Never commit it.
   .pytest_cache/
                                                                                                                   library.db is the local SQLite file (tests may 
                                                                                                                   use it).
   VybeSchool · LibraryDesk

# --- PAGE 27 ---
                                             app/main.py (first version)
                                                                                                                                                        Cohort D7 · D12
Part 1 · First endpoint
                                                                                                                   FastAPI() creates the app.
   from fastapi import FastAPI 
   app = FastAPI(title="LibraryDesk", version="1.0.0")  @app.get is a decorator that registers the 
                                                                                                                   route (D7).
   @app.get("/health") 
                                                                                                                   A health check lets Render ask: are 
   def health(): 
                                                                                                                   you alive?
       return {"status": "ok"}
   VybeSchool · LibraryDesk

# --- PAGE 28 ---
                                             Run the server
                                                                                                                                                             Cohort D12
Part 1 · First endpoint
                                                                                                                   uv run uses the project's .venv, no 
   uv run fastapi dev app/main.py 
                                                                                                                   activate needed.
   # then open in the browser: 
   # http://127.0.0.1:8000/health -> {"status":"ok"}  dev mode reloads when you save a file.
   # http://127.0.0.1:8000/docs -> Swagger UI
                                                                                                                   /docs is generated automatically (D12).
   VybeSchool · LibraryDesk

# --- PAGE 29 ---
                       First commit
                                                                                                                                                              Cohort D9
Part 1 · Git
                                                                                                                   git status shows what changed.
   git status 
   git add . 
   git commit -m "Set up project with uv and health endpoint" Commit messages say WHAT and WHY in 
                                                                                                                   one line.
                                                                                                                   We commit after every part.
   VybeSchool · LibraryDesk

# --- PAGE 30 ---

Cohort checkpoint · D1 · D5 · D7 · D9 · D12
Part 1 complete
   D1 Setup: project, .venv and dependencies are created by uv
   D5 Modules: the app package with __init__.py files
   D7 Decorators: @app.get registers the health route
   D9 Git: .gitignore and the first commit
   D12 FastAPI basics: first route and the /docs page
VybeSchool · LibraryDesk

# --- PAGE 31 ---
Part 2 · Day 1
Settings, Neon and models
Neon Postgres, .env, config, database engine, three tables

# --- PAGE 32 ---
Part 2 · Decision
Decision: Neon Postgres is our database
    We finalise Neon Postgres, a free cloud database, for the whole project.
   1 It is real Postgres, the same database we would use in a job.
   2 The free plan is enough: 1 GB storage and 100 compute hours a month.
   3 Class and the live site use the same database, so no surprises on deploy.
   4 Render wipes local files on restart, so a SQLite file would lose data.
VybeSchool · LibraryDesk

# --- PAGE 33 ---
Part 2 · Neon
Create the free Neon database
   1 Open console.neon.com and sign up (GitHub, Google or email).
   2 Create a project named librarydesk. Pick the region closest to you.
   3 Open the Connect dialog and copy the connection string.
   4 The password is inside that string. It is a secret: it goes only in .env.
   5 Later you can open the Tables or SQL Editor pages to see your data.
VybeSchool · LibraryDesk

# --- PAGE 34 ---
                                   .env (in the project root)
                                                                                                                                                              Cohort D6
Part 2 · Settings
   DATABASE_URL=postgresql://USER:PASSWORD@ep-xxxxxx.REGION.aws.neon.tech/DBNAME?sslmode=require 
   SECRET_KEY=paste-64-random-characters-here 
   LIBRARIAN_PASSWORD=choose-a-strong-password
  Paste YOUR string from Neon, not  No quotes and no spaces around the  This file never goes to Git or into 
  this example. = sign. a screenshot.
   VybeSchool · LibraryDesk

# --- PAGE 35 ---
                                   Make a secret key
                                                                                                                                                             Cohort D22
Part 2 · Settings
                                                                                                                   Copy the output into SECRET_KEY.
   uv run python -c "import secrets; print(secrets.token_hex(32))"
                                                                                                                   64 hex characters are 32 bytes. That is the 
                                                                                                                   minimum PyJWT recommends.
                                                                                                                   Every student and the live site get 
                                                                                                                   different keys.
   VybeSchool · LibraryDesk

# --- PAGE 36 ---
                                   app/config.py (1/2)
                                                                                                                                                        Cohort D6 · D13
Part 2 · Settings
   from pydantic_settings import BaseSettings, SettingsConfigDict 
   class Settings(BaseSettings): 
       database_url: str = "sqlite:///./library.db" 
       secret_key: str # no default: the app refuses to start without it 
       access_token_minutes: int = 60 
       loan_days: int = 14 
       max_active_loans: int = 3 
       fine_per_day: int = 5 # rupees per late day 
       librarian_email: str = "librarian@librarydesk.com" 
       librarian_password: str = "Librarian@123" # dev default, override it in .env 
       model_config = SettingsConfigDict(env_file=".env")
  Settings is a Pydantic model that reads  secret_key has no default: the app refuses  sqlalchemy_url fixes the Neon URL for 
  .env (D6, D13). to start without it. psycopg 3.
   VybeSchool · LibraryDesk

# --- PAGE 37 ---
                                   app/config.py (2/2)
                                                                                                                                                        Cohort D6 · D13
Part 2 · Settings
       @property 
       def sqlalchemy_url(self) -> str: 
           # Neon gives postgresql://... SQLAlchemy + psycopg 3 wants postgresql+psycopg:// 
           if self.database_url.startswith("postgresql://"): 
               return self.database_url.replace("postgresql://", "postgresql+psycopg://", 1) 
           return self.database_url 
   settings = Settings()
  The property rewrites postgresql:// to postgresql+psycopg://. SQLAlchemy needs to know which driver to use.
   VybeSchool · LibraryDesk

# --- PAGE 38 ---
Part 2 · Settings
How Settings finds each value
  Order Source Example
  1 Environment variable on the computer or on Render DATABASE_URL set in Render dashboard
  2 The .env file DATABASE_URL=postgresql://...
  3 The default written in the class database_url: str = sqlite:///./library.db
VybeSchool · LibraryDesk

# --- PAGE 39 ---
                                   app/database.py
                                                                                                                                                             Cohort D17
Part 2 · Database
   from sqlalchemy import create_engine 
   from sqlalchemy.orm import DeclarativeBase, sessionmaker 
   from app.config import settings 
   url = settings.sqlalchemy_url 
   # SQLite refuses to share a connection between threads unless we say it is fine 
   connect_args = {"check_same_thread": False} if url.startswith("sqlite") else {} 
   # pool_pre_ping: Neon suspends idle databases, so test a connection before using it 
   engine = create_engine(url, connect_args=connect_args, pool_pre_ping=True) 
   SessionLocal = sessionmaker(bind=engine, expire_on_commit=False) 
   class Base(DeclarativeBase): 
       pass
  engine is the connection to the database. SessionLocal makes one session  Base is the parent class of every 
                                                            per request. table (D4).
   VybeSchool · LibraryDesk

# --- PAGE 40 ---
Part 2 · Database
SQL words you already know
  Word Meaning In our tables
  Primary key A column that identifies each row users.id
  Foreign key A column that points to a row in another table loans.user_id -> users.id
  Unique No two rows may share this value users.email, books.isbn
  Index A shortcut that makes searching fast index=True on email, title, author
  NOT NULL The value is required Mapped[int] without | None
  Relationship SQLAlchemy shortcut to related rows user.loans, loan.book
VybeSchool · LibraryDesk

# --- PAGE 41 ---
                                app/models.py (imports and User)
                                                                                                                                                        Cohort D4 · D17
Part 2 · Models
   from datetime import date 
   from sqlalchemy import ForeignKey, String 
   from sqlalchemy.orm import Mapped, mapped_column, relationship 
   from app.database import Base 
   class User(Base): 
       __tablename__ = "users" 
       id: Mapped[int] = mapped_column(primary_key=True) 
       name: Mapped[str] = mapped_column(String(80)) 
       email: Mapped[str] = mapped_column(String(120), unique=True, index=True) 
       hashed_password: Mapped[str] = mapped_column(String(255)) 
       role: Mapped[str] = mapped_column(String(20), default="member") 
       loans: Mapped[list["Loan"]] = relationship(back_populates="user")
  A table is a class that inherits Base (D4). Mapped[str] is a type hint that  role defaults to member.
                                                            SQLAlchemy reads (D7).
   VybeSchool · LibraryDesk

# --- PAGE 42 ---
                                app/models.py (Book)
                                                                                                                                                             Cohort D17
Part 2 · Models
                                                                                                                   copies_total never changes by itself.
   class Book(Base): 
       __tablename__ = "books" 
                                                                                                                   copies_available goes down on borrow and 
       id: Mapped[int] = mapped_column(primary_key=True) 
                                                                                                                   up on return.
       title: Mapped[str] = mapped_column(String(200), index=True) 
       author: Mapped[str] = mapped_column(String(120), index=True) 
       isbn: Mapped[str] = mapped_column(String(13), unique=True)  isbn is unique, so the same book cannot be 
       copies_total: Mapped[int]  added twice.
       copies_available: Mapped[int] 
       loans: Mapped[list["Loan"]] = relationship(back_populates="book")
   VybeSchool · LibraryDesk

# --- PAGE 43 ---
                                app/models.py (Loan)
                                                                                                                                                       Cohort D16 · D17
Part 2 · Models
   class Loan(Base): 
       __tablename__ = "loans" 
       id: Mapped[int] = mapped_column(primary_key=True) 
       user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True) 
       book_id: Mapped[int] = mapped_column(ForeignKey("books.id"), index=True) 
       borrowed_on: Mapped[date] 
       due_on: Mapped[date] 
       returned_on: Mapped[date | None] 
       fine: Mapped[int] = mapped_column(default=0) 
       user: Mapped["User"] = relationship(back_populates="loans") 
       book: Mapped["Book"] = relationship(back_populates="loans")
  user_id and book_id are foreign keys. returned_on is empty until the book  back_populates links both sides of 
                                                            comes back. a relationship.
   VybeSchool · LibraryDesk

# --- PAGE 44 ---
Part 2 · Models
Reading the column syntax
  Code Meaning
  Mapped[int] Integer column, value required
  Mapped[date | None] Date column that may be empty
  mapped_column(primary_key=True) This column is the primary key
  mapped_column(String(120), unique=True, index=True) Text up to 120 characters, no duplicates, fast to search
  mapped_column(ForeignKey("users.id")) Value must exist in users.id
  relationship(back_populates="user") Python link to related rows, kept in sync both ways
VybeSchool · LibraryDesk

# --- PAGE 45 ---
                                                 app/main.py (adds start-up table 
Part 2 · Create 
                                                                                                                                                              Cohort 
the tables
                                                 creation) D17
   from contextlib import asynccontextmanager 
   from fastapi import FastAPI 
   from app import models # noqa: F401 (makes the tables known to SQLAlchemy) 
   from app.database import Base, engine 
   @asynccontextmanager 
   async def lifespan(app: FastAPI): 
       Base.metadata.create_all(engine) # create any missing tables at startup 
       yield 
   app = FastAPI(title="LibraryDesk", version="1.0.0", lifespan=lifespan) 
   @app.get("/health") 
   def health(): 
       return {"status": "ok"}
  lifespan runs once when the server starts. create_all only creates missing tables, it  We replace this with Alembic in Part 7.
                                                            never changes existing ones.
   VybeSchool · LibraryDesk

# --- PAGE 46 ---
Part 2 · Verify
See the tables in Neon
   1 Save .env, then run: uv run fastapi dev app/main.py
   2 Watch the terminal. There should be no red errors.
   3 In Neon open the Tables page. You should see users, books and loans.
   4 Open the SQL Editor and run: select * from users; It returns no rows yet.
   5 Commit: git add . then git commit -m "Add settings, database and models"
VybeSchool · LibraryDesk

# --- PAGE 47 ---
Part 2 · Troubleshooting
Common errors in this part
  Error Likely cause Fix
  secret_key Field required .env missing or no SECRET_KEY line Create .env in the project root
  password authentication failed Wrong password in DATABASE_URL Copy the string from Neon again
  No module named 'psycopg' Driver not installed uv add "psycopg[binary]"
  could not translate host name Typo in the host, or no internet Re-copy the string, check Wi-Fi
  No module named 'app' Running from the wrong folder cd into the project root
VybeSchool · LibraryDesk

# --- PAGE 48 ---

Cohort checkpoint · D4 · D6 · D7 · D16 · D17
Part 2 complete
   D4 OOP: tables are classes that inherit Base
   D6 Files: settings and secrets live in .env
   D7 Typing: Mapped[int] and Mapped[date | None]
   D16 SQL and Postgres: Neon database, keys, unique, index
   D17 SQLAlchemy: engine, session, models and relationships
VybeSchool · LibraryDesk

# --- PAGE 49 ---
Part 3 · Day 1
Pydantic schemas
Request and response shapes with validation

# --- PAGE 50 ---
Part 3 · Schemas
Model vs schema
                                   SQLAlchemy model Pydantic schema
  File models.py schemas.py
  Describes A table in the database The JSON going into or out of the API
  Checks data? No, the database enforces limits Yes, before any code runs
  Example User (has hashed_password) UserCreate in, UserOut out
  Secrets May contain the password hash UserOut leaves it out on purpose
VybeSchool · LibraryDesk

# --- PAGE 51 ---
                                  app/schemas.py (users and token) (1/2)
                                                                                                                                                             Cohort D13
Part 3 · Schemas
                                                                                                                   Field(min_length=8) rejects 
   from datetime import date 
                                                                                                                   short passwords.
   from typing import Optional 
   from pydantic import BaseModel, ConfigDict, EmailStr, Field  EmailStr checks the email format.
                                                                                                                   from_attributes lets Pydantic read a 
   # ---------- users ---------- 
                                                                                                                   SQLAlchemy object.
   class UserCreate(BaseModel): 
       name: str = Field(min_length=2, max_length=80) 
       email: EmailStr 
       password: str = Field(min_length=8, max_length=128) 
   class UserOut(BaseModel): 
       model_config = ConfigDict(from_attributes=True) 
       id: int 
       name: str 
       email: str 
       role: str
   VybeSchool · LibraryDesk

# --- PAGE 52 ---
                                  app/schemas.py (users and token) (2/2)
                                                                                                                                                             Cohort D13
Part 3 · Schemas
                                                                                                                   Continued from the previous slide.
   class Token(BaseModel): 
       access_token: str 
       token_type: str = "bearer"
   VybeSchool · LibraryDesk

# --- PAGE 53 ---
                                  app/schemas.py (books) (1/2)
                                                                                                                                                             Cohort D13
Part 3 · Schemas
   # ---------- books ---------- 
   class BookCreate(BaseModel): 
       title: str = Field(min_length=1, max_length=200) 
       author: str = Field(min_length=1, max_length=120) 
       isbn: str = Field(min_length=10, max_length=13) 
       copies_total: int = Field(ge=1, le=100) 
   class BookUpdate(BaseModel): 
       title: Optional[str] = Field(default=None, min_length=1, max_length=200) 
       author: Optional[str] = Field(default=None, min_length=1, max_length=120) 
   class BookOut(BaseModel): 
       model_config = ConfigDict(from_attributes=True)
  BookCreate: everything required. BookUpdate: everything optional (PATCH). BookOut: what clients see, with 
                                                                                                                       copies_available.
   VybeSchool · LibraryDesk

# --- PAGE 54 ---
                                  app/schemas.py (books) (2/2)
                                                                                                                                                             Cohort D13
Part 3 · Schemas
       id: int 
       title: str 
       author: str 
       isbn: str 
       copies_total: int 
       copies_available: int
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 55 ---
                                  app/schemas.py (loans)
                                                                                                                                                             Cohort D13
Part 3 · Schemas
                                                                                                                   LoanOut contains the whole BookOut 
   # ---------- loans ---------- 
                                                                                                                   inside it.
   class LoanOut(BaseModel): 
       model_config = ConfigDict(from_attributes=True) 
                                                                                                                   returned_on is Optional: empty while the 
       id: int  book is out.
       user_id: int 
       borrowed_on: date 
                                                                                                                   FastAPI builds the nested JSON for us.
       due_on: date 
       returned_on: Optional[date] = None 
       fine: int 
       book: BookOut
   VybeSchool · LibraryDesk

# --- PAGE 56 ---
Part 3 · Schemas
Validation rules we just wrote
  Field Rule Error type when broken
  name 2 to 80 characters string_too_short
  password 8 to 128 characters string_too_short
  isbn 10 to 13 characters string_too_short
  copies_total 1 to 100 greater_than_equal
  BookUpdate.title Optional, but not empty if sent string_too_short
VybeSchool · LibraryDesk

# --- PAGE 57 ---
                             Break the schema on purpose
                                                                                                                                                             Cohort D13
Part 3 · Try it
   uv run python -c "from app.schemas import BookCreate; BookCreate(title='X', author='Y', isbn='123', copies_total=0)" 
   # you will see: 
   # 2 validation errors for BookCreate 
   # isbn 
   # String should have at least 10 characters [type=string_too_short, ...] 
   # copies_total 
   # Input should be greater than or equal to 1 [type=greater_than_equal, ...]
  Pydantic lists every problem at once. Each error names the field and the reason. In the API this becomes a 422 response.
   VybeSchool · LibraryDesk

# --- PAGE 58 ---
                             PATCH uses exclude_unset
                                                                                                                                                             Cohort D13
Part 3 · Try it
                                                                                                                   exclude_unset keeps only what the 
   >>> from app.schemas import BookUpdate 
                                                                                                                   client sent.
   >>> BookUpdate(title="New").model_dump(exclude_unset=True) 
   {'title': 'New'} 
   >>> BookUpdate().model_dump(exclude_unset=True)  Without it, author would be overwritten 
   {}  with None.
   >>> BookUpdate(title="New").model_dump() 
   {'title': 'New', 'author': None}
   VybeSchool · LibraryDesk

# --- PAGE 59 ---

Cohort checkpoint · D13
Part 3 complete
   D13 Pydantic: BaseModel, Field rules, Optional, EmailStr
   D13 Response models: UserOut hides the password hash
   D11 Status 422: how bad input is reported
VybeSchool · LibraryDesk

# --- PAGE 60 ---
Part 4 · Day 2
Books: the read API
Dependencies, router, search, filters and pagination

# --- PAGE 61 ---
                                         app/deps.py (first version)
                                                                                                                                                       Cohort D14 · D17
Part 4 · Dependency
                                                                                                                   A dependency is a function FastAPI calls for 
   from app.database import SessionLocal 
                                                                                                                   us (D14).
   def get_db():  yield gives the session to the route.
       db = SessionLocal() 
       try: 
                                                                                                                   finally always closes it, even if the route fails.
           yield db 
       finally: 
           db.close()
   VybeSchool · LibraryDesk

# --- PAGE 62 ---
Part 4 · Router
Why routers
  Without routers With routers
  Every route is in main.py One file per topic: auth.py, books.py, loans.py
  Hard to find anything Open books.py for anything about books
  Same URL prefix typed again and again prefix="/books" written once
  Docs are one long list tags group the routes in /docs
VybeSchool · LibraryDesk

# --- PAGE 63 ---
                                            app/routers/books.py (start)
                                                                                                                                                  Cohort D2 · D11 · D15
Part 4 · Books router
                                                                                                                   The helper is used by several routes (D2).
   from fastapi import APIRouter, Depends, HTTPException, Query 
   from sqlalchemy import select 
   from sqlalchemy.orm import Session 
                                                                                                                   db.get(Book, id) finds one row by 
                                                                                                                   primary key.
   from app.deps import get_db 
   from app.models import Book 
   from app.schemas import BookOut  HTTPException turns into a JSON 
                                                                                                                   error response.
   router = APIRouter(prefix="/books", tags=["books"]) 
   def get_book_or_404(db: Session, book_id: int) -> Book: 
       book = db.get(Book, book_id) 
       if book is None: 
           raise HTTPException(status_code=404, detail="Book not found") 
       return book
   VybeSchool · LibraryDesk

# --- PAGE 64 ---
                                            List, search and paginate
                                                                                                                                                  Cohort D11 · D12 · D17
Part 4 · Books router
                                                                                                                   q and author are optional query parameters.
   @router.get("", response_model=list[BookOut]) 
   def list_books( 
       q: str | None = None,  ilike is a case-insensitive search.
       author: str | None = None, 
       available: bool = False, 
                                                                                                                   skip and limit make pages. Query(ge=0) 
       skip: int = Query(0, ge=0), 
                                                                                                                   validates them.
       limit: int = Query(10, ge=1, le=50), 
       db: Session = Depends(get_db), 
   ): 
       stmt = select(Book).order_by(Book.title) 
       if q: 
           stmt = stmt.where(Book.title.ilike(f"%{q}%")) 
       if author: 
           stmt = stmt.where(Book.author.ilike(f"%{author}%")) 
       if available: 
           stmt = stmt.where(Book.copies_available > 0) 
       return db.scalars(stmt.offset(skip).limit(limit)).all()
   VybeSchool · LibraryDesk

# --- PAGE 65 ---
                                            Get one book
                                                                                                                                                       Cohort D12 · D15
Part 4 · Books router
                                                                                                                   A path parameter: the id is in the URL.
   @router.get("/{book_id}", response_model=BookOut) 
   def get_book(book_id: int, db: Session = Depends(get_db)): 
       return get_book_or_404(db, book_id) response_model=BookOut hides everything 
                                                                                                                   not in the schema.
   VybeSchool · LibraryDesk

# --- PAGE 66 ---
                                   app/main.py (add the books router)
                                                                                                                                                             Cohort D12
Part 4 · Connect
                                                                                                                   Two new lines: the import and 
   from contextlib import asynccontextmanager 
                                                                                                                   include_router.
   from fastapi import FastAPI 
                                                                                                                   Every new router is plugged in the same way.
   from app import models # noqa: F401 
   from app.database import Base, engine 
   from app.routers import books 
   @asynccontextmanager 
   async def lifespan(app: FastAPI): 
       Base.metadata.create_all(engine) 
       yield 
   app = FastAPI(title="LibraryDesk", version="1.0.0", lifespan=lifespan) 
   app.include_router(books.router) 
   @app.get("/health") 
   def health(): 
       return {"status": "ok"}
   VybeSchool · LibraryDesk

# --- PAGE 67 ---
                                         app/seed.py (books only) (1/2)
                                                                                                                                                         Cohort D3 · D6
Part 4 · Sample data
                                                                                                                   Tuples: (title, author, isbn, copies).
   from sqlalchemy import select 
   from app.database import Base, SessionLocal, engine 
                                                                                                                   The if check makes it safe to run twice.
   from app.models import Book 
                                                                                                                   Sample data only. The ISBNs are made- BOOKS = [ 
       ("Atomic Habits", "James Clear", "9781847941831", 3),  up examples.
       ("The Pragmatic Programmer", "Andrew Hunt", "9780135957059", 2), 
       ("Clean Code", "Robert C. Martin", "9780132350884", 2), 
       ("Python Crash Course", "Eric Matthes", "9781718502703", 4), 
       ("Deep Work", "Cal Newport", "9781455586691", 1), 
       ("Think Like a Programmer", "V. Anton Spraul", "9781593274245", 2), 
   ] 
   def run() -> None: 
       Base.metadata.create_all(engine) 
       with SessionLocal() as db: 
           for title, author, isbn, copies in BOOKS: 
               if not db.scalar(select(Book).where(Book.isbn == isbn)): 
                   db.add(Book(title=title, author=author, isbn=isbn, 
                               copies_total=copies, copies_available=copies)) 
           db.commit() 
       print("Seed done:", len(BOOKS), "books")
   VybeSchool · LibraryDesk

# --- PAGE 68 ---
                                         app/seed.py (books only) (2/2)
                                                                                                                                                         Cohort D3 · D6
Part 4 · Sample data
                                                                                                                   Continued from the previous slide.
   if __name__ == "__main__": 
       run()
   VybeSchool · LibraryDesk

# --- PAGE 69 ---
                                           Run the seed, then the server
                                                                                                                                                              Cohort D5
Part 4 · Run and test
                                                                                                                   -m app.seed runs the file as part of 
   uv run python -m app.seed 
                                                                                                                   the package.
   # Seed done: 6 books 
   uv run fastapi dev app/main.py Running it from the project root matters.
                                                                                                                   Check the new rows in the Neon 
                                                                                                                   Tables page.
   VybeSchool · LibraryDesk

# --- PAGE 70 ---
Part 4 · Test in /docs
Try these in Swagger UI
  Request Expected result
  GET /books 6 books, ordered by title
  GET /books?q=clean Only Clean Code
  GET /books?author=cal Only Deep Work
  GET /books?limit=2&skip=2 The 3rd and 4th books
  GET /books?limit=0 422: limit must be at least 1
  GET /books/1 One book
  GET /books/999 404 Book not found
VybeSchool · LibraryDesk

# --- PAGE 71 ---

Cohort checkpoint · D11 · D12 · D14 · D15 · D17
Part 4 complete
   D11 HTTP and REST: GET, status codes 404 and 422
   D12 FastAPI: routers, path and query parameters
   D14 Dependencies: get_db with yield
   D15 CRUD project: read endpoints with helper function
   D17 SQLAlchemy: select, where, ilike, offset, limit
VybeSchool · LibraryDesk

# --- PAGE 72 ---
Part 5 · Day 2
Auth and roles
Signup, login, JWT, password hashing, member vs librarian

# --- PAGE 73 ---
Part 5 · Concepts
Authentication vs authorization
                                Authentication Authorization
  Question Who are you? What may you do?
  How Email + password -> token Check the role in the token's user
  Failure 401 Unauthorized 403 Forbidden
  In our code get_current_user require_librarian
  Example Anu logs in Anu cannot add a book
VybeSchool · LibraryDesk

# --- PAGE 74 ---
Part 5 · Concepts
How JWT login works
   1 1. Client sends email and password to POST /auth/login.
   2 2. Server finds the user and verifies the password hash.
   3 3. Server creates a signed token (JWT) with the user id and an expiry time.
   4 4. Client stores the token and sends it in every request: Authorization: Bearer <token>.
   5 5. Server checks the signature and expiry, loads the user, then runs the route.
VybeSchool · LibraryDesk

# --- PAGE 75 ---
Part 5 · Concepts
Passwords: never store them plain
  Method Safe? Why
  Plain text password No A database leak exposes every password
  Encrypted password No The key can leak and it can be reversed
  Hashed with Argon2 Yes One-way, slow on purpose, salted
VybeSchool · LibraryDesk

# --- PAGE 76 ---
                                   app/security.py (hashing)
                                                                                                                                                             Cohort D22
Part 5 · Security
                                                                                                                   PasswordHash.recommended() picks 
   from datetime import datetime, timedelta, timezone 
                                                                                                                   Argon2.
   import jwt 
   from pwdlib import PasswordHash  hash() on signup, verify() on login.
   from app.config import settings 
                                                                                                                   We never write our own cryptography.
   ALGORITHM = "HS256" 
   password_hash = PasswordHash.recommended() # Argon2 
   def hash_password(password: str) -> str: 
       return password_hash.hash(password) 
   def verify_password(plain: str, hashed: str) -> bool: 
       return password_hash.verify(plain, hashed)
   VybeSchool · LibraryDesk

# --- PAGE 77 ---
                                   app/security.py (tokens)
                                                                                                                                                       Cohort D21 · D22
Part 5 · Security
   def create_access_token(user_id: int) -> str: 
       expires = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_minutes) 
       payload = {"sub": str(user_id), "exp": expires} 
       return jwt.encode(payload, settings.secret_key, algorithm=ALGORITHM) 
   def decode_access_token(token: str) -> int | None: 
       """Return the user id inside the token, or None if the token is bad or expired.""" 
       try: 
           payload = jwt.decode(token, settings.secret_key, algorithms=[ALGORITHM]) 
           return int(payload["sub"]) 
       except (jwt.InvalidTokenError, KeyError, ValueError): 
           return None
  sub is the user id. exp is the expiry. decode returns None for any bad token. int(payload["sub"]) turns the text back into 
                                                                                                                       a number.
   VybeSchool · LibraryDesk

# --- PAGE 78 ---
                                            app/deps.py (full version) (1/3)
                                                                                                                                                Cohort D14 · D21 · D22
Part 5 · Dependencies
   from fastapi import Depends, HTTPException, status 
   from fastapi.security import OAuth2PasswordBearer 
   from sqlalchemy.orm import Session 
   from app.database import SessionLocal 
   from app.models import User 
   from app.security import decode_access_token 
   oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login") 
   def get_db(): 
       db = SessionLocal() 
       try: 
           yield db 
       finally: 
           db.close()
  oauth2_scheme reads the Bearer token  get_current_user returns the User or  require_librarian builds on 
  from the header. raises 401. get_current_user and raises 403.
   VybeSchool · LibraryDesk

# --- PAGE 79 ---
                                            app/deps.py (full version) (2/3)
                                                                                                                                                Cohort D14 · D21 · D22
Part 5 · Dependencies
   def get_current_user( 
       token: str = Depends(oauth2_scheme), 
       db: Session = Depends(get_db), 
   ) -> User: 
       credentials_error = HTTPException( 
           status_code=status.HTTP_401_UNAUTHORIZED, 
           detail="Could not validate credentials", 
           headers={"WWW-Authenticate": "Bearer"}, 
       ) 
       user_id = decode_access_token(token) 
       if user_id is None: 
           raise credentials_error 
       user = db.get(User, user_id) 
       if user is None: 
           raise credentials_error 
       return user
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 80 ---
                                            app/deps.py (full version) (3/3)
                                                                                                                                                Cohort D14 · D21 · D22
Part 5 · Dependencies
   def require_librarian(user: User = Depends(get_current_user)) -> User: 
       if user.role != "librarian": 
           raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Librarians only") 
       return user
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 81 ---
                                          app/routers/auth.py (signup) (1/2)
                                                                                                                                                 Cohort D11 · D13 · D22
Part 5 · Auth router
   from fastapi import APIRouter, Depends, HTTPException, status 
   from fastapi.security import OAuth2PasswordRequestForm 
   from sqlalchemy import select 
   from sqlalchemy.orm import Session 
   from app.deps import get_current_user, get_db 
   from app.models import User 
   from app.schemas import Token, UserCreate, UserOut 
   from app.security import create_access_token, hash_password, verify_password 
   router = APIRouter(prefix="/auth", tags=["auth"]) 
   @router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED) 
   def signup(data: UserCreate, db: Session = Depends(get_db)): 
       email = data.email.lower() 
       if db.scalar(select(User).where(User.email == email)): 
           raise HTTPException(status_code=409, detail="Email already registered")
  The role is never read from the request. Emails are lower-cased so Anu@ and  409 Conflict for a duplicate email.
                                                            anu@ match.
   VybeSchool · LibraryDesk

# --- PAGE 82 ---
                                          app/routers/auth.py (signup) (2/2)
                                                                                                                                                 Cohort D11 · D13 · D22
Part 5 · Auth router
       user = User(name=data.name, email=email, hashed_password=hash_password(data.password)) 
       db.add(user) 
       db.commit() 
       db.refresh(user) 
       return user
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 83 ---
                                          app/routers/auth.py (login and me)
                                                                                                                                                             Cohort D21
Part 5 · Auth router
   @router.post("/login", response_model=Token) 
   def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)): 
       user = db.scalar(select(User).where(User.email == form.username.lower())) 
       if user is None or not verify_password(form.password, user.hashed_password): 
           raise HTTPException( 
               status_code=status.HTTP_401_UNAUTHORIZED, 
               detail="Incorrect email or password", 
               headers={"WWW-Authenticate": "Bearer"}, 
           ) 
       return Token(access_token=create_access_token(user.id)) 
   @router.get("/me", response_model=UserOut) 
   def me(user: User = Depends(get_current_user)): 
       return user
  OAuth2PasswordRequestForm uses the  The same error for wrong email and  /auth/me returns the logged-in user.
  field name username, we put the emai l wrong password.
  in it.
   VybeSchool · LibraryDesk

# --- PAGE 84 ---
                                   app/main.py (add the auth router)
                                                                                                                                                             Cohort D12
Part 5 · Connect
                                                                                                                   The rest of main.py is unchanged.
   from app.routers import auth, books 
   ... 
   app.include_router(auth.router) 
   app.include_router(books.router)
   VybeSchool · LibraryDesk

# --- PAGE 85 ---
                                         app/seed.py (add the librarian)
                                                                                                                                                             Cohort D22
Part 5 · Sample data
   from app.config import settings 
   from app.models import Book, User 
   from app.security import hash_password 
   ... 
   def run() -> None: 
       Base.metadata.create_all(engine) 
       with SessionLocal() as db: 
           if not db.scalar(select(User).where(User.email == settings.librarian_email)): 
               db.add(User(name="Head Librarian", 
                           email=settings.librarian_email, 
                           hashed_password=hash_password(settings.librarian_password), 
                           role="librarian")) 
           for title, author, isbn, copies in BOOKS: 
               ...
  Add the imports at the top and the if block  The password comes from .env, never from  Run: uv run python -m app.seed
  inside run(). the code.
   VybeSchool · LibraryDesk

# --- PAGE 86 ---
Part 5 · Test in /docs
Test the login in Swagger UI
   1 POST /auth/signup with name, a gmail-style email, and an 8+ character password: 201.
   2 Send the same signup again: 409 Email already registered.
   3 Click Authorize (top right), enter the email in username and the password.
   4 GET /auth/me: you see your user, role member, and no password.
   5 Log out, then GET /auth/me again: 401 Not authenticated.
VybeSchool · LibraryDesk

# --- PAGE 87 ---
                                                  Update the imports in books.py
                                                                                                                                                              Cohort D5
Part 5 · Librarian routes
                                                                                                                   More imports for the new routes.
   from fastapi import APIRouter, Depends, HTTPException, Query, status 
   from sqlalchemy import func, select 
   from sqlalchemy.orm import Session  Loan is used to protect books that 
                                                                                                                   were borrowed.
   from app.deps import get_db, require_librarian 
   from app.models import Book, Loan, User 
   from app.schemas import BookCreate, BookOut, BookUpdate
   VybeSchool · LibraryDesk

# --- PAGE 88 ---
                                                  Create a book (librarian only)
                                                                                                                                                      Cohort D14 · D22
Part 5 · Librarian routes
   @router.post("", response_model=BookOut, status_code=status.HTTP_201_CREATED) 
   def create_book( 
       data: BookCreate, 
       db: Session = Depends(get_db), 
       librarian: User = Depends(require_librarian), 
   ): 
       if db.scalar(select(Book).where(Book.isbn == data.isbn)): 
           raise HTTPException(status_code=409, detail="ISBN already exists") 
       book = Book(**data.model_dump(), copies_available=data.copies_total) 
       db.add(book) 
       db.commit() 
       db.refresh(book) 
       return book
  Depends(require_librarian) is the whole  model_dump() turns the schema into  copies_available starts equa l
  permission check. a dictionary. to copies_total.
   VybeSchool · LibraryDesk

# --- PAGE 89 ---
                                                  Update a book with PATCH
                                                                                                                                                       Cohort D13 · D15
Part 5 · Librarian routes
                                                                                                                   exclude_unset keeps only what the 
   @router.patch("/{book_id}", response_model=BookOut) 
                                                                                                                   client sent.
   def update_book( 
       book_id: int, 
       data: BookUpdate,  setattr(book, field, value) sets an attribute 
       db: Session = Depends(get_db),  by name.
       librarian: User = Depends(require_librarian), 
   ): 
                                                                                                                   Then commit and refresh to read the 
       book = get_book_or_404(db, book_id) 
                                                                                                                   saved row.
       for field, value in data.model_dump(exclude_unset=True).items(): 
           setattr(book, field, value) 
       db.commit() 
       db.refresh(book) 
       return book
   VybeSchool · LibraryDesk

# --- PAGE 90 ---
                                                  Delete a book
                                                                                                                                                       Cohort D15 · D16
Part 5 · Librarian routes
   @router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT) 
   def delete_book( 
       book_id: int, 
       db: Session = Depends(get_db), 
       librarian: User = Depends(require_librarian), 
   ): 
       book = get_book_or_404(db, book_id) 
       loan_count = db.scalar(select(func.count()).select_from(Loan).where(Loan.book_id == book_id)) 
       if loan_count: 
           raise HTTPException(status_code=409, detail="Book has loan history and cannot be deleted") 
       db.delete(book) 
       db.commit()
  204 means success with no body. Books with loan history cannot be  func.count() asks the database to count.
                                                            deleted: 409.
   VybeSchool · LibraryDesk

# --- PAGE 91 ---
Part 5 · Summary
Which status code, when?
  Code Name Where we use it
  200 / 201 / 204 OK / Created / No content Reads and updates / signup, create, borrow / delete
  400 Bad request Borrow limit of 3 reached
  401 Unauthorized No token, bad token, wrong password
  403 Forbidden A member calls a librarian route
  404 Not found Book or loan id does not exist
  409 Conflict Duplicate email or ISBN, no copies left
  422 Unprocessable Pydantic validation failed (automatic)
VybeSchool · LibraryDesk

# --- PAGE 92 ---
Part 5 · Security
Security checklist
  Check Where in the project
  Passwords hashed with Argon2 security.py
  Role never accepted from the client UserCreate has no role field
  Secret key in .env, 32+ bytes config.py and .env
  Tokens expire access_token_minutes = 60
  Same error for bad email or bad password auth.py login
  Responses never include the hash UserOut
VybeSchool · LibraryDesk

# --- PAGE 93 ---

Cohort checkpoint · D11 · D14 · D15 · D21 · D22
Part 5 complete
   D21 Auth and JWT: signup, login, token, /auth/me
   D22 RBAC and security: roles, hashing, 401 vs 403
   D14 Dependencies: get_current_user and require_librarian
   D15 CRUD: create, update (PATCH) and delete
   D11 HTTP status codes in a real API
VybeSchool · LibraryDesk

# --- PAGE 94 ---
Part 6 · Day 3
Loans: the business logic
Borrow, return, fines, transactions and layers

# --- PAGE 95 ---
Part 6 · Rules to code
Every rule has a line of code
  Rule Where it lives Result when broken
  Loan period is 14 days settings.loan_days due_on = today + 14
  Max 3 active loans settings.max_active_loans 400
  No copies left book.copies_available < 1 409
  Same book twice any(loan.book_id == book_id) 409
  Fine Rs 5 per late day calculate_fine() fine saved on return
  Only owner or librarian returns user.role check 403
  Already returned loan.returned_on is not None 409
VybeSchool · LibraryDesk

# --- PAGE 96 ---
Part 6 · Architecture
Layers: who does what
  Layer File Job Must NOT
  Router routers/loans.py Receive request, call service, return  Contain business rules
                                                                        result
  Service services/loan_service.py Rules, checks, fines, commit Know about HTTP requests
  Model models.py Describe tables Contain logic about loans
  Schema schemas.py Validate and shape JSON Touch the database
VybeSchool · LibraryDesk

# --- PAGE 97 ---
                                loan_service.py (fine rule)
                                                                                                                                                  Cohort D2 · D5 · D23
Part 6 · Service
                                                                                                                   A pure function: same input, same 
   import logging 
                                                                                                                   output (D2).
   from datetime import date, timedelta 
   from fastapi import HTTPException 
                                                                                                                   max(late_days, 0) avoids negative fines.
   from sqlalchemy import select 
   from sqlalchemy.orm import Session 
                                                                                                                   Easy to test with no database.
   from app.config import settings 
   from app.models import Book, Loan, User 
   logger = logging.getLogger("librarydesk") 
   def calculate_fine(due_on: date, returned_on: date) -> int: 
       """Rupees owed: fine_per_day for every day after the due date.""" 
       late_days = (returned_on - due_on).days 
       return max(late_days, 0) * settings.fine_per_day
   VybeSchool · LibraryDesk

# --- PAGE 98 ---
                                borrow_book (checks)
                                                                                                                                                      Cohort D19 · D23
Part 6 · Service
   def borrow_book(db: Session, user: User, book_id: int) -> Loan: 
       # with_for_update locks this book row until commit, so two people 
       # cannot grab the last copy together (Postgres; SQLite ignores it) 
       book = db.scalar(select(Book).where(Book.id == book_id).with_for_update()) 
       if book is None: 
           raise HTTPException(status_code=404, detail="Book not found") 
       if book.copies_available < 1: 
           raise HTTPException(status_code=409, detail="No copies available") 
       active = db.scalars( 
           select(Loan).where(Loan.user_id == user.id, Loan.returned_on.is_(None)) 
       ).all() 
       if len(active) >= settings.max_active_loans: 
           raise HTTPException( 
               status_code=400, 
               detail=f"Borrow limit reached ({settings.max_active_loans} books)", 
           ) 
       if any(loan.book_id == book_id for loan in active): 
           raise HTTPException(status_code=409, detail="You already have this book")
  with_for_update locks the book row. Each rule is a guard: check, then raise. Different problems get different 
                                                                                                                       status codes.
   VybeSchool · LibraryDesk

# --- PAGE 99 ---
                                borrow_book (the action)
                                                                                                                                                             Cohort D19
Part 6 · Service
       today = date.today() 
       loan = Loan( 
           user_id=user.id, 
           book_id=book.id, 
           borrowed_on=today, 
           due_on=today + timedelta(days=settings.loan_days), 
       ) 
       book.copies_available -= 1 
       db.add(loan) 
       db.commit() # loan row and copies_available change together 
       db.refresh(loan) 
       logger.info("user %s borrowed book %s", user.id, book.id) 
       return loan
  Two changes: a new loan row and  One commit saves both, or neither. refresh reloads the row with its new id.
  copies_available - 1.
   VybeSchool · LibraryDesk

# --- PAGE 100 ---
Part 6 · Transactions
What a transaction gives us
  Without a transaction With one commit
  Loan saved, then crash: copies never reduced Neither is saved
  Two users read copies = 1 at once Row lock: the second waits
  Stock count drifts from reality Stock and loans always agree
VybeSchool · LibraryDesk

# --- PAGE 101 ---
                                return_book
                                                                                                                                                      Cohort D19 · D22
Part 6 · Service
   def return_book(db: Session, user: User, loan_id: int) -> Loan: 
       loan = db.get(Loan, loan_id) 
       if loan is None: 
           raise HTTPException(status_code=404, detail="Loan not found") 
       if loan.user_id != user.id and user.role != "librarian": 
           raise HTTPException(status_code=403, detail="This is not your loan") 
       if loan.returned_on is not None: 
           raise HTTPException(status_code=409, detail="Already returned") 
       book = db.scalar(select(Book).where(Book.id == loan.book_id).with_for_update()) 
       today = date.today() 
       loan.returned_on = today 
       loan.fine = calculate_fine(loan.due_on, today) 
       book.copies_available += 1 
       db.commit() 
       db.refresh(loan) 
       logger.info("loan %s returned, fine %s", loan.id, loan.fine) 
       return loan
  Owner or librarian only. Fine is calculated and saved on the loan. copies_available goes back up, in the 
                                                                                                                       same commit.
   VybeSchool · LibraryDesk

# --- PAGE 102 ---
                                         routers/loans.py (borrow and return) 
Part 6 · Loans 
                                                                                                                                                  Cohort D12 · D14 
router
                                         (1/2) · D23
   from datetime import date 
   from fastapi import APIRouter, Depends, Query, status 
   from sqlalchemy import select 
   from sqlalchemy.orm import Session, joinedload 
   from app.deps import get_current_user, get_db, require_librarian 
   from app.models import Loan, User 
   from app.schemas import LoanOut 
   from app.services import loan_service 
   router = APIRouter(tags=["loans"])
  The routes are short: they only cal l Any logged-in user can borrow. Return checks ownership inside 
  the service. the service.
   VybeSchool · LibraryDesk

# --- PAGE 103 ---
                                         routers/loans.py (borrow and return) 
Part 6 · Loans 
                                                                                                                                                  Cohort D12 · D14 
router
                                         (2/2) · D23
   @router.post("/books/{book_id}/borrow", response_model=LoanOut, status_code=status.HTTP_201_CREATED) 
   def borrow( 
       book_id: int, 
       db: Session = Depends(get_db), 
       user: User = Depends(get_current_user), 
   ): 
       return loan_service.borrow_book(db, user, book_id) 
   @router.post("/loans/{loan_id}/return", response_model=LoanOut) 
   def return_loan( 
       loan_id: int, 
       db: Session = Depends(get_db), 
       user: User = Depends(get_current_user), 
   ): 
       return loan_service.return_book(db, user, loan_id)
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 104 ---
                                            routers/loans.py (lists) (1/2)
                                                                                                                                                       Cohort D17 · D19
Part 6 · Loans router
   @router.get("/loans/me", response_model=list[LoanOut]) 
   def my_loans( 
       db: Session = Depends(get_db), 
       user: User = Depends(get_current_user), 
   ): 
       stmt = ( 
           select(Loan) 
           .where(Loan.user_id == user.id) 
           .options(joinedload(Loan.book)) 
           .order_by(Loan.id.desc()) 
       ) 
       return db.scalars(stmt).all()
  joinedload fetches the book in the  Without it: one query per loan (the  Overdue = not returned and due date 
  same query. N+1 problem). before today.
   VybeSchool · LibraryDesk

# --- PAGE 105 ---
                                            routers/loans.py (lists) (2/2)
                                                                                                                                                       Cohort D17 · D19
Part 6 · Loans router
   @router.get("/loans", response_model=list[LoanOut]) 
   def all_loans( 
       overdue: bool = False, 
       skip: int = Query(0, ge=0), 
       limit: int = Query(20, ge=1, le=100), 
       db: Session = Depends(get_db), 
       librarian: User = Depends(require_librarian), 
   ): 
       stmt = select(Loan).options(joinedload(Loan.book)).order_by(Loan.id.desc()) 
       if overdue: 
           stmt = stmt.where(Loan.returned_on.is_(None), Loan.due_on < date.today()) 
       return db.scalars(stmt.offset(skip).limit(limit)).all()
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 106 ---
                                   app/main.py (add the loans router)
                                                                                                                                                             Cohort D12
Part 6 · Connect
                                                                                                                   The same two-line pattern again.
   from app.routers import auth, books, loans 
   ... 
   app.include_router(auth.router) 
   app.include_router(books.router) 
   app.include_router(loans.router)
   VybeSchool · LibraryDesk

# --- PAGE 107 ---
Part 6 · Test in /docs
Test the whole flow in Swagger UI
   1 Login as a member. Borrow book 1: 201, due date is today + 14.
   2 GET /books/1: copies_available went down by one.
   3 Borrow book 1 again: 409 You already have this book.
   4 Borrow books 2, 3, 4 in turn: the 4th active loan returns 400.
   5 POST /loans/{id}/return: fine 0, copies back up.
   6 Login as librarian: GET /loans?overdue=true works. As a member: 403.
VybeSchool · LibraryDesk

# --- PAGE 108 ---
Part 6 · Summary
Status codes of the loan endpoints
  Endpoint Success Errors
  POST /books/{id}/borrow 201 404, 409 no copies, 409 duplicate, 400 limit, 401
  POST /loans/{id}/return 200 404, 403, 409 already returned, 401
  GET /loans/me 200 401
  GET /loans 200 401, 403
VybeSchool · LibraryDesk

# --- PAGE 109 ---

Cohort checkpoint · D2 · D5 · D19 · D23
Part 6 complete
   D2 Functions: calculate_fine and small helpers
   D5 Modules and errors: services package, HTTPException
   D19 Transactions: one commit, row lock, indexes on foreign keys
   D23 Clean architecture: router, service, model, schema
VybeSchool · LibraryDesk

# --- PAGE 110 ---
Part 7 · Day 3
Migrations with Alembic
Change the database safely without deleting data

# --- PAGE 111 ---
Part 7 · Why
The problem with create_all
  Situation What happens
  Table does not exist create_all creates it
  Table exists, you add a phone column to the User model create_all does nothing. The column is NOT added
  Query uses User.phone Error: column users.phone does not exist
  Fix by dropping the table All real data is lost
VybeSchool · LibraryDesk

# --- PAGE 112 ---
                                Add Alembic and create its folder
                                                                                                                                                             Cohort D18
Part 7 · Install
                                                                                                                   alembic init creates the folder structure.
   uv add alembic 
   uv run alembic init migrations 
                                                                                                                   Add alembic with uv add, like any package.
   # you now have: 
   # alembic.ini settings file (we leave it alone) 
   # migrations/env.py the file we edit 
   # migrations/versions/ migration files appear here
   VybeSchool · LibraryDesk

# --- PAGE 113 ---
                                      migrations/env.py: add near the top
                                                                                                                                                             Cohort D18
Part 7 · Configure
                                                                                                                   Take the URL from our settings, 
   from app import models # noqa: F401 (so the tables are registered) 
                                                                                                                   not alembic.ini.
   from app.config import settings 
   from app.database import Base 
                                                                                                                   target_metadata tells Alembic which tables 
   config = context.config 
                                                                                                                   we want.
   config.set_main_option("sqlalchemy.url", settings.sqlalchemy_url) 
   target_metadata = Base.metadata Replace the existing target_metadata = 
                                                                                                                   None line.
   VybeSchool · LibraryDesk

# --- PAGE 114 ---
Part 7 · Reset
Hand over to Alembic: three small changes
   1 Drop the tables Neon already has: in the Neon SQL Editor run drop table loans, books, users;
   2 In main.py delete the lifespan function, its imports and lifespan=lifespan.
   3 In seed.py delete the Base.metadata.create_all(engine) line and its imports.
   4 From now on only Alembic changes the table structure.
VybeSchool · LibraryDesk

# --- PAGE 115 ---
                                           app/main.py after Alembic
                                                                                                                                                             Cohort D18
Part 7 · Final main.py
                                                                                                                   No lifespan, no create_all.
   import logging 
   from fastapi import FastAPI  logging.basicConfig makes our logger.info 
                                                                                                                   lines visible.
   from app.routers import auth, books, loans 
   logging.basicConfig(level=logging.INFO) 
   app = FastAPI(title="LibraryDesk", version="1.0.0") 
   app.include_router(auth.router) 
   app.include_router(books.router) 
   app.include_router(loans.router) 
   @app.get("/health") 
   def health(): 
       return {"status": "ok"}
   VybeSchool · LibraryDesk

# --- PAGE 116 ---
                                 Create and apply the first migration
                                                                                                                                                             Cohort D18
Part 7 · Migrate
                                                                                                                   autogenerate compares models with 
   uv run alembic revision --autogenerate -m "create tables" 
                                                                                                                   the database.
   uv run alembic upgrade head 
   uv run python -m app.seed
                                                                                                                   Open the new file in migrations/versions and 
                                                                                                                   read it.
                                                                                                                   upgrade head applies every migration not 
                                                                                                                   yet applied.
                                                                                                                   Then seed again.
   VybeSchool · LibraryDesk

# --- PAGE 117 ---
                                   Add a phone column the right way
                                                                                                                                                             Cohort D18
Part 7 · Practice
                                                                                                                   The existing rows keep their data.
   # 1. models.py, inside class User: 
   phone: Mapped[str | None] = mapped_column(String(15)) 
                                                                                                                   The column is nullable, so old rows are valid.
   # 2. then run: 
   uv run alembic revision --autogenerate -m "add phone to users" 
                                                                                                                   downgrade -1 undoes the last migration.
   uv run alembic upgrade head 
   # changed your mind? go back one step: 
   uv run alembic downgrade -1
   VybeSchool · LibraryDesk

# --- PAGE 118 ---
Part 7 · Cheat sheet
Alembic commands
  Command What it does
  alembic revision --autogenerate -m "msg" Create a migration from model changes
  alembic upgrade head Apply all new migrations
  alembic downgrade -1 Undo the last migration
  alembic current Show which migration the database is on
  alembic history List all migrations
VybeSchool · LibraryDesk

# --- PAGE 119 ---

Cohort checkpoint · D18 · D16
Part 7 complete
   D18 Migrations: init, autogenerate, upgrade, downgrade
   D16 Postgres: the structure now lives in versioned files
VybeSchool · LibraryDesk

# --- PAGE 120 ---
Part 8 · Day 4
Testing the API
pytest, TestClient, fixtures and an in-memory test database

# --- PAGE 121 ---
Part 8 · Why
Why we write tests
  Without tests With tests
  Click through /docs after every change Run one command: uv run pytest
  Break the fine rule, never notice A test fails immediately
  Afraid to change code Change code, tests tell you what broke
  Tests use the real Neon data Tests use a throw-away in-memory database
VybeSchool · LibraryDesk

# --- PAGE 122 ---
                             Add pytest and configure it
                                                                                                                                                              Cohort D8
Part 8 · Setup
                                                                                                                   --dev puts it in a development-only group.
   uv add --dev pytest httpx 
   # then add to pyproject.toml:  httpx is needed by FastAPI's TestClient.
   [tool.pytest.ini_options] 
   pythonpath = ["."] 
                                                                                                                   pythonpath lets tests import the 
   testpaths = ["tests"]
                                                                                                                   app package.
   VybeSchool · LibraryDesk

# --- PAGE 123 ---
                                 tests/conftest.py (database and client) 
Part 8 · 
                                                                                                                                                  Cohort D8 · D14 
Fixtures
                                 (1/3) · D24
   import os 
   # must be set BEFORE the app is imported, because Settings reads it at import time 
   os.environ.setdefault("SECRET_KEY", "pytest-secret-key-pytest-secret-key-123456") 
   import pytest 
   from fastapi.testclient import TestClient 
   from sqlalchemy import create_engine 
   from sqlalchemy.orm import sessionmaker 
   from sqlalchemy.pool import StaticPool 
   from app.database import Base 
   from app.deps import get_db 
   from app.main import app 
   from app.models import Book, User 
   from app.security import hash_password
  SECRET_KEY is set before the app  StaticPool shares one in- dependency_overrides swaps get_db for 
  is imported. memory database. the test database.
   VybeSchool · LibraryDesk

# --- PAGE 124 ---
                                 tests/conftest.py (database and client) 
Part 8 · 
                                                                                                                                                  Cohort D8 · D14 
Fixtures
                                 (2/3) · D24
   # one in-memory SQLite database shared by every thread of a test 
   engine = create_engine( 
       "sqlite://", 
       connect_args={"check_same_thread": False}, 
       poolclass=StaticPool, 
   ) 
   TestingSession = sessionmaker(bind=engine, expire_on_commit=False) 
   @pytest.fixture() 
   def db(): 
       Base.metadata.create_all(engine) 
       session = TestingSession() 
       yield session 
       session.close() 
       Base.metadata.drop_all(engine)
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 125 ---
                                 tests/conftest.py (database and client) 
Part 8 · 
                                                                                                                                                  Cohort D8 · D14 
Fixtures
                                 (3/3) · D24
   @pytest.fixture() 
   def client(db): 
       def override_get_db(): 
           yield db 
       app.dependency_overrides[get_db] = override_get_db 
       yield TestClient(app) # no "with": we skip the startup (create_all) on purpose 
       app.dependency_overrides.clear()
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 126 ---
                                  tests/conftest.py (helpers) (1/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Fixtures
   def make_user(db, email, role="member", password="password123"): 
       user = User(name="Test User", email=email, hashed_password=hash_password(password), role=role) 
       db.add(user) 
       db.commit() 
       return user 
   def login_headers(client, email, password="password123"): 
       res = client.post("/auth/login", data={"username": email, "password": password}) 
       return {"Authorization": f"Bearer {res.json()['access_token']}"} 
   @pytest.fixture() 
   def member_headers(client, db): 
       make_user(db, "anu@gmail.com") 
       return login_headers(client, "anu@gmail.com")
  make_user inserts a user directly in the  login_headers returns the  Fixtures give each test exactly what 
  test database. Authorization header. it needs.
   VybeSchool · LibraryDesk

# --- PAGE 127 ---
                                  tests/conftest.py (helpers) (2/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Fixtures
   @pytest.fixture() 
   def librarian_headers(client, db): 
       make_user(db, "boss@gmail.com", role="librarian") 
       return login_headers(client, "boss@gmail.com") 
   @pytest.fixture() 
   def book(db): 
       b = Book(title="Clean Code", author="Robert C. Martin", isbn="9780132350884", 
                copies_total=2, copies_available=2) 
       db.add(b) 
       db.commit() 
       return b
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 128 ---
                             tests/test_auth.py (1/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_signup_creates_member(client): 
       res = client.post("/auth/signup", json={"name": "Anu", "email": "anu@gmail.com", "password": "password123"}) 
       assert res.status_code == 201 
       body = res.json() 
       assert body["role"] == "member" 
       assert "password" not in body and "hashed_password" not in body 
   def test_signup_duplicate_email(client): 
       data = {"name": "Anu", "email": "anu@gmail.com", "password": "password123"} 
       client.post("/auth/signup", json=data) 
       assert client.post("/auth/signup", json=data).status_code == 409 
   def test_signup_short_password_is_422(client): 
       res = client.post("/auth/signup", json={"name": "Anu", "email": "anu@gmail.com", "password": "123"}) 
       assert res.status_code == 422
  Each test checks one behaviour. assert fails the test if the condition is false. Names describe the expected result.
   VybeSchool · LibraryDesk

# --- PAGE 129 ---
                             tests/test_auth.py (2/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_login_and_me(client, member_headers): 
       res = client.get("/auth/me", headers=member_headers) 
       assert res.status_code == 200 
       assert res.json()["email"] == "anu@gmail.com" 
   def test_wrong_password_is_401(client, db): 
       from tests.conftest import make_user 
       make_user(db, "kiran@gmail.com") 
       res = client.post("/auth/login", data={"username": "kiran@gmail.com", "password": "wrong-pass"}) 
       assert res.status_code == 401 
   def test_me_without_token_is_401(client): 
       assert client.get("/auth/me").status_code == 401
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 130 ---
                             tests/test_books.py (1/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_list_books_is_public(client, book): 
       res = client.get("/books") 
       assert res.status_code == 200 
       assert res.json()[0]["title"] == "Clean Code" 
   def test_search_by_title(client, book): 
       assert len(client.get("/books", params={"q": "clean"}).json()) == 1 
       assert client.get("/books", params={"q": "python"}).json() == [] 
   def test_member_cannot_create_book(client, member_headers): 
       body = {"title": "Deep Work", "author": "Cal Newport", "isbn": "9781455586691", "copies_total": 1} 
       assert client.post("/books", json=body, headers=member_headers).status_code == 403 
   def test_create_book_needs_login(client): 
       body = {"title": "Deep Work", "author": "Cal Newport", "isbn": "9781455586691", "copies_total": 1} 
       assert client.post("/books", json=body).status_code == 401
  Public routes need no headers. Protected routes: test both 401 and 403. PATCH test checks that the author did 
                                                                                                                       not change.
   VybeSchool · LibraryDesk

# --- PAGE 131 ---
                             tests/test_books.py (2/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_librarian_creates_and_duplicate_isbn_is_409(client, librarian_headers): 
       body = {"title": "Deep Work", "author": "Cal Newport", "isbn": "9781455586691", "copies_total": 1} 
       first = client.post("/books", json=body, headers=librarian_headers) 
       assert first.status_code == 201 
       assert first.json()["copies_available"] == 1 
       assert client.post("/books", json=body, headers=librarian_headers).status_code == 409 
   def test_patch_changes_only_sent_fields(client, librarian_headers, book): 
       res = client.patch(f"/books/{book.id}", json={"title": "Clean Code 2"}, headers=librarian_headers) 
       assert res.json()["title"] == "Clean Code 2" 
       assert res.json()["author"] == "Robert C. Martin" 
   def test_missing_book_is_404(client): 
       assert client.get("/books/999").status_code == 404
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 132 ---
                             tests/test_loans.py (borrow) (1/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   from datetime import date, timedelta 
   from app.models import Book, Loan 
   from app.services.loan_service import calculate_fine 
   from tests.conftest import login_headers, make_user 
   def test_borrow_reduces_copies(client, member_headers, book): 
       res = client.post(f"/books/{book.id}/borrow", headers=member_headers) 
       assert res.status_code == 201 
       assert res.json()["due_on"] == str(date.today() + timedelta(days=14)) 
       assert client.get(f"/books/{book.id}").json()["copies_available"] == 1 
   def test_cannot_borrow_same_book_twice(client, member_headers, book): 
       client.post(f"/books/{book.id}/borrow", headers=member_headers) 
       assert client.post(f"/books/{book.id}/borrow", headers=member_headers).status_code == 409
  The limit test borrows four books and checks the status codes. The result list [201, 201, 201, 400] shows the rule.
   VybeSchool · LibraryDesk

# --- PAGE 133 ---
                             tests/test_loans.py (borrow) (2/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_no_copies_left_is_409(client, db, member_headers, book): 
       book.copies_available = 0 
       db.commit() 
       assert client.post(f"/books/{book.id}/borrow", headers=member_headers).status_code == 409 
   def test_borrow_limit_is_three(client, db, member_headers): 
       for i in range(4): 
           db.add(Book(title=f"Book {i}", author="A", isbn=f"978000000000{i}", copies_total=1, copies_available=1)) 
       db.commit() 
       codes = [client.post(f"/books/{i}/borrow", headers=member_headers).status_code for i in (1, 2, 3, 4)] 
       assert codes == [201, 201, 201, 400]
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 134 ---
                             tests/test_loans.py (return and fines) (1/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_return_on_time_has_no_fine(client, member_headers, book): 
       loan_id = client.post(f"/books/{book.id}/borrow", headers=member_headers).json()["id"] 
       res = client.post(f"/loans/{loan_id}/return", headers=member_headers) 
       assert res.status_code == 200 
       assert res.json()["fine"] == 0 
       assert client.get(f"/books/{book.id}").json()["copies_available"] == 2 
   def test_late_return_fine(client, db, member_headers, book): 
       loan_id = client.post(f"/books/{book.id}/borrow", headers=member_headers).json()["id"] 
       loan = db.get(Loan, loan_id) 
       loan.due_on = date.today() - timedelta(days=3) # pretend it is 3 days late 
       db.commit() 
       res = client.post(f"/loans/{loan_id}/return", headers=member_headers) 
       assert res.json()["fine"] == 15 # 3 days x Rs 5
  We move due_on back 3 days to fake a  3 days x Rs 5 = 15. The last test is a unit test with no client.
  late return.
   VybeSchool · LibraryDesk

# --- PAGE 135 ---
                             tests/test_loans.py (return and fines) (2/2)
                                                                                                                                                       Cohort D8 · D24
Part 8 · Tests
   def test_cannot_return_someone_elses_loan(client, db, member_headers, book): 
       loan_id = client.post(f"/books/{book.id}/borrow", headers=member_headers).json()["id"] 
       make_user(db, "ravi@gmail.com") 
       other = login_headers(client, "ravi@gmail.com") 
       assert client.post(f"/loans/{loan_id}/return", headers=other).status_code == 403 
   def test_all_loans_is_librarian_only(client, member_headers, librarian_headers): 
       assert client.get("/loans", headers=member_headers).status_code == 403 
       assert client.get("/loans", headers=librarian_headers).status_code == 200 
   def test_calculate_fine_unit(): 
       due = date(2026, 12, 15) 
       assert calculate_fine(due, due) == 0 
       assert calculate_fine(due, due - timedelta(days=2)) == 0 
       assert calculate_fine(due, due + timedelta(days=4)) == 20
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 136 ---
                         Run the tests
                                                                                                                                                              Cohort D8
Part 8 · Run
                                                                                                                   The project has 22 tests.
   uv run pytest 
   uv run pytest -v # one line per test 
   uv run pytest tests/test_auth.py # one file  Green dots mean passed, F means failed.
   uv run pytest -k "fine" # tests with fine in the name
                                                                                                                   Read the first failure first.
   VybeSchool · LibraryDesk

# --- PAGE 137 ---
                                   Break it on purpose
                                                                                                                                                              Cohort D8
Part 8 · Practice
                                                                                                                   A test that never fails is not proven.
   # in loan_service.py change: 
   return max(late_days, 0) * settings.fine_per_day 
   # to:  Break the code, see red, then fix it.
   return max(late_days, 0) * 50 
                                                                                                                   Undo the change before moving on.
   uv run pytest -k "fine" 
   # test_late_return_fine fails: 150 != 15
   VybeSchool · LibraryDesk

# --- PAGE 138 ---
Part 8 · Troubleshooting
Common test errors
  Error Cause Fix
  Field required: secret_key SECRET_KEY set after importing the app Keep the os.environ line first in conftest.py
  No module named 'app' pythonpath missing Add pytest settings to pyproject.toml
  No module named 'httpx' httpx not installed uv add --dev httpx
  no such table Tables not created Use the db fixture through client
  email is not valid Reserved test domain Use gmail-style test emails
VybeSchool · LibraryDesk

# --- PAGE 139 ---

Cohort checkpoint · D8 · D13 · D14 · D24
Part 8 complete
   D8 pytest: tests, assert, fixtures, -k and -v
   D14 Dependencies: dependency_overrides in tests
   D13 Validation: 422 cases are tested
   D24 API testing: TestClient, auth headers, status codes
VybeSchool · LibraryDesk

# --- PAGE 140 ---
Part 9 · Day 4
The frontend
Plain HTML, CSS and a little JavaScript

# --- PAGE 141 ---
Part 9 · Idea
How the browser talks to the API
   1 The browser loads index.html, login.html or loans.html from /static.
   2 JavaScript calls our API with fetch(), the same endpoints we tested in /docs.
   3 After login the token is saved in localStorage and sent as a Bearer header.
   4 Same server serves both pages and API, so there are no CORS problems.
   5 Not a cohort topic: copy the files and focus on how they call the API.
VybeSchool · LibraryDesk

# --- PAGE 142 ---
                                   app/main.py (serve the static folder)
                                                                                                                                                             Cohort D12
Part 9 · Connect
                                                                                                                   html=True serves index.html for /.
   from fastapi.staticfiles import StaticFiles 
   ... 
                                                                                                                   It must come after the routers.
   # keep this LAST: it catches every path that no API route matched 
                                                                                                                   The static folder must exist or the app wil l app.mount("/", StaticFiles(directory="static", html=True), name="static")
                                                                                                                   not start.
   VybeSchool · LibraryDesk

# --- PAGE 143 ---
                           static/css/style.css (1/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   :root { 
     --ink: #1d2433; 
     --paper: #f7f4ec; 
     --card: #ffffff; 
     --accent: #1f6f5c; 
     --warn: #b3261e; 
     --line: #e2dccb; 
   } 
   * { box-sizing: border-box; } 
   [hidden] { display: none !important; } 
   body { 
     margin: 0; 
     font-family: system-ui, sans-serif; 
     background: var(--paper); 
     color: var(--ink); 
   }
  Plain CSS, no framework. Copy it as it is.
   VybeSchool · LibraryDesk

# --- PAGE 144 ---
                           static/css/style.css (2/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   header { 
     display: flex; 
     justify-content: space-between; 
     align-items: center; 
     padding: 14px 24px; 
     background: var(--ink); 
   } 
   header a, header .who { color: #fff; text-decoration: none; margin-left: 16px; } 
   .brand { font-weight: 700; font-size: 20px; margin-left: 0; } 
   main { max-width: 960px; margin: 0 auto; padding: 24px; } 
   .row { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 20px; align-items: center; } 
   .stack { display: flex; flex-direction: column; gap: 10px; } 
   .two { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; } 
   .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; }
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 145 ---
                           static/css/style.css (3/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   .card, .panel { 
     background: var(--card); 
     border: 1px solid var(--line); 
     border-radius: 12px; 
     padding: 16px; 
   } 
   .panel { margin-bottom: 20px; } 
   .card h3 { margin: 0 0 6px; } 
   .muted { color: #6b6a63; margin: 0 0 10px; font-size: 14px; } 
   input { padding: 9px 12px; border: 1px solid var(--line); border-radius: 8px; font-size: 15px; } 
   button { 
     padding: 9px 16px; border: 0; border-radius: 8px; 
     background: var(--accent); color: #fff; font-size: 15px; cursor: pointer; 
   } 
   button.link { background: none; padding: 0; margin-left: 16px; text-decoration: underline; } 
   .badge { font-size: 13px; padding: 3px 10px; border-radius: 20px; } 
   .badge.ok { background: #dff3ea; color: var(--accent); } 
   .badge.none { background: #f8dcd9; color: var(--warn); }
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 146 ---
                           static/css/style.css (4/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   .message { padding: 0; margin-bottom: 14px; border-radius: 8px; } 
   .message.ok, .message.error { padding: 10px 14px; } 
   .message.ok { background: #dff3ea; color: var(--accent); } 
   .message.error { background: #f8dcd9; color: var(--warn); } 
   table { width: 100%; border-collapse: collapse; background: var(--card); border-radius: 12px; overflow: hidden; } 
   th, td { text-align: left; padding: 12px 14px; border-bottom: 1px solid var(--line); } 
   .late { color: var(--warn); font-weight: 700; } 
   @media (max-width: 700px) { .two { grid-template-columns: 1fr; } }
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 147 ---
                           static/index.html (1/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   <!DOCTYPE html> 
   <html lang="en"> 
   <head> 
     <meta charset="UTF-8"> 
     <meta name="viewport" content="width=device-width, initial-scale=1"> 
     <title>LibraryDesk · Books</title> 
     <link rel="stylesheet" href="/css/style.css"> 
   </head> 
   <body> 
     <header> 
       <a class="brand" href="/">LibraryDesk</a> 
       <nav id="nav"></nav> 
     </header> 
     <main> 
       <h1>Books</h1> 
       <div id="message" class="message"></div>
  The book list and search box. books.js fills the list.
   VybeSchool · LibraryDesk

# --- PAGE 148 ---
                           static/index.html (2/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
       <section id="add-book" class="panel" hidden> 
         <h2>Add a book (librarian)</h2> 
         <form id="add-form" class="row"> 
           <input name="title" placeholder="Title" required> 
           <input name="author" placeholder="Author" required> 
           <input name="isbn" placeholder="ISBN (10-13 characters)" minlength="10" maxlength="13" required> 
           <input name="copies" type="number" min="1" value="1" required> 
           <button type="submit">Add</button> 
         </form> 
       </section> 
       <form id="search-form" class="row"> 
         <input id="q" placeholder="Search by title"> 
         <label><input id="available" type="checkbox"> Available only</label> 
         <button type="submit">Search</button> 
       </form> 
       <div id="book-list" class="grid"></div> 
     </main>
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 149 ---
                           static/index.html (3/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
     <script src="/js/app.js"></script> 
     <script src="/js/books.js"></script> 
   </body> 
   </html>
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 150 ---
                           static/login.html (1/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   <!DOCTYPE html> 
   <html lang="en"> 
   <head> 
     <meta charset="UTF-8"> 
     <meta name="viewport" content="width=device-width, initial-scale=1"> 
     <title>LibraryDesk · Login</title> 
     <link rel="stylesheet" href="/css/style.css"> 
   </head> 
   <body> 
     <header> 
       <a class="brand" href="/">LibraryDesk</a> 
       <nav id="nav"></nav> 
     </header>
  Login and signup forms in one page. login.js handles both.
   VybeSchool · LibraryDesk

# --- PAGE 151 ---
                           static/login.html (2/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
     <main> 
       <div id="message" class="message"></div> 
       <div class="two"> 
         <section class="panel"> 
           <h2>Login</h2> 
           <form id="login-form" class="stack"> 
             <input name="email" type="email" placeholder="Email" required> 
             <input name="password" type="password" placeholder="Password" required> 
             <button type="submit">Login</button> 
           </form> 
         </section>
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 152 ---
                           static/login.html (3/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
         <section class="panel"> 
           <h2>Create an account</h2> 
           <form id="signup-form" class="stack"> 
             <input name="name" placeholder="Your name" minlength="2" required> 
             <input name="email" type="email" placeholder="Email" required> 
             <input name="password" type="password" placeholder="Password (8+ characters)" minlength="8" required> 
             <button type="submit">Sign up</button> 
           </form> 
         </section> 
       </div> 
     </main> 
     <script src="/js/app.js"></script> 
     <script src="/js/login.js"></script> 
   </body> 
   </html>
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 153 ---
                           static/loans.html (1/2)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   <!DOCTYPE html> 
   <html lang="en"> 
   <head> 
     <meta charset="UTF-8"> 
     <meta name="viewport" content="width=device-width, initial-scale=1"> 
     <title>LibraryDesk · My loans</title> 
     <link rel="stylesheet" href="/css/style.css"> 
   </head> 
   <body> 
     <header> 
       <a class="brand" href="/">LibraryDesk</a> 
       <nav id="nav"></nav> 
     </header>
  Shows the logged-in user's loans. A librarian also sees all loans.
   VybeSchool · LibraryDesk

# --- PAGE 154 ---
                           static/loans.html (2/2)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
     <main> 
       <h1>My loans</h1> 
       <div id="message" class="message"></div> 
       <table> 
         <thead> 
           <tr><th>Book</th><th>Borrowed</th><th>Due</th><th>Status</th><th></th></tr> 
         </thead> 
         <tbody id="loan-rows"></tbody> 
       </table> 
     </main> 
     <script src="/js/app.js"></script> 
     <script src="/js/loans.js"></script> 
   </body> 
   </html>
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 155 ---
                           static/js/app.js (shared helpers) (1/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   // ---------- small helpers used by every page ---------- 
   function getToken() { 
     return localStorage.getItem("token"); 
   } 
   function getUser() { 
     return JSON.parse(localStorage.getItem("user") || "null"); 
   } 
   // turn text into safe HTML (stops <script> typed into a book title from running) 
   function esc(text) { 
     const div = document.createElement("div"); 
     div.textContent = text; 
     return div.innerHTML; 
   }
  api() adds the token and handles errors. esc() escapes text to stop HTML injection. renderNav() shows different links when 
                                                                                                                       logged in.
   VybeSchool · LibraryDesk

# --- PAGE 156 ---
                           static/js/app.js (shared helpers) (2/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   async function api(path, options = {}) { 
     const headers = { ...(options.headers || {}) }; 
     if (getToken()) headers["Authorization"] = "Bearer " + getToken(); 
     if (options.json) { 
       headers["Content-Type"] = "application/json"; 
       options.body = JSON.stringify(options.json); 
     } 
     const res = await fetch(path, { ...options, headers }); 
     if (res.status === 204) return null; 
     const data = await res.json().catch(() => ({})); 
     if (!res.ok) { 
       if (res.status === 401 && getToken()) logout(); // token expired 
       // FastAPI sends a string for our errors and a list for 422 validation errors 
       const detail = typeof data.detail === "string" ? data.detail : "Please check your input"; 
       throw new Error(detail); 
     } 
     return data; 
   }
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 157 ---
                           static/js/app.js (shared helpers) (3/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   function logout() { 
     localStorage.removeItem("token"); 
     localStorage.removeItem("user"); 
     location.href = "/login.html"; 
   } 
   function renderNav() { 
     const user = getUser(); 
     const links = ['<a href="/">Books</a>']; 
     if (user) { 
       links.push('<a href="/loans.html">My loans</a>'); 
       links.push(`<span class="who">${esc(user.name)}</span>`); 
       links.push('<button id="logout" class="link">Logout</button>'); 
     } else { 
       links.push('<a href="/login.html">Login</a>'); 
     } 
     document.getElementById("nav").innerHTML = links.join("");
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 158 ---
                           static/js/app.js (shared helpers) (4/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
     const button = document.getElementById("logout"); 
     if (button) button.addEventListener("click", logout); 
   } 
   function showMessage(text, isError = false) { 
     const box = document.getElementById("message"); 
     box.textContent = text; 
     box.className = "message " + (isError ? "error" : "ok"); 
   } 
   renderNav();
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 159 ---
                           static/js/login.js (1/2)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
                                                                                                                   Login sends form-encoded data, 
   const loginForm = document.getElementById("login-form"); 
                                                                                                                   like Swagger.
   const signupForm = document.getElementById("signup-form"); 
   loginForm.addEventListener("submit", async (event) => { 
                                                                                                                   Signup sends JSON.
     event.preventDefault(); 
     const form = new FormData(loginForm); 
     try { 
       // /auth/login expects form fields called "username" and "password" 
       const body = new URLSearchParams({ 
         username: form.get("email"), 
         password: form.get("password"), 
       }); 
       const token = await api("/auth/login", { method: "POST", body }); 
       localStorage.setItem("token", token.access_token); 
       const user = await api("/auth/me"); 
       localStorage.setItem("user", JSON.stringify(user)); 
       location.href = "/"; 
     } catch (err) { 
       showMessage(err.message, true); 
     } 
   });
   VybeSchool · LibraryDesk

# --- PAGE 160 ---
                           static/js/login.js (2/2)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
                                                                                                                   Continued from the previous slide.
   signupForm.addEventListener("submit", async (event) => { 
     event.preventDefault(); 
     const form = new FormData(signupForm); 
     try { 
       await api("/auth/signup", { 
         method: "POST", 
         json: { 
           name: form.get("name"), 
           email: form.get("email"), 
           password: form.get("password"), 
         }, 
       }); 
       showMessage("Account created. You can log in now."); 
       signupForm.reset(); 
     } catch (err) { 
       showMessage(err.message, true); 
     } 
   });
   VybeSchool · LibraryDesk

# --- PAGE 161 ---
                           static/js/books.js (1/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   const list = document.getElementById("book-list"); 
   function bookCard(b) { 
     const canBorrow = getUser() && b.copies_available > 0; 
     return `<article class="card"> 
       <h3>${esc(b.title)}</h3> 
       <p class="muted">${esc(b.author)} · ISBN ${esc(b.isbn)}</p> 
       <p><span class="badge ${b.copies_available ? "ok" : "none"}">${b.copies_available} of ${b.copies_total} available</span></p> 
       ${canBorrow ? `<button data-borrow-id="${b.id}">Borrow</button>` : ""} 
     </article>`; 
   } 
   async function loadBooks() { 
     const params = new URLSearchParams({ limit: 50 }); 
     const q = document.getElementById("q").value.trim(); 
     if (q) params.set("q", q); 
     if (document.getElementById("available").checked) params.set("available", "true");
  Loads books with the search and available filters. Borrow buttons show only when logged in.
   VybeSchool · LibraryDesk

# --- PAGE 162 ---
                           static/js/books.js (2/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
     try { 
       const books = await api("/books?" + params); 
       list.innerHTML = books.map(bookCard).join("") || "<p>No books found.</p>"; 
     } catch (err) { 
       showMessage(err.message, true); 
     } 
   } 
   // one listener for every Borrow button (they are created later by loadBooks) 
   list.addEventListener("click", async (event) => { 
     const id = event.target.dataset.borrowId; 
     if (!id) return; 
     try { 
       const loan = await api(`/books/${id}/borrow`, { method: "POST" }); 
       showMessage(`Borrowed! Please return it by ${loan.due_on}.`); 
       loadBooks(); 
     } catch (err) { 
       showMessage(err.message, true); 
     } 
   });
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 163 ---
                           static/js/books.js (3/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   document.getElementById("search-form").addEventListener("submit", (event) => { 
     event.preventDefault(); 
     loadBooks(); 
   }); 
   document.getElementById("available").addEventListener("change", loadBooks); 
   // librarians also see the "add a book" form 
   const user = getUser(); 
   if (user && user.role === "librarian") { 
     document.getElementById("add-book").hidden = false; 
     document.getElementById("add-form").addEventListener("submit", async (event) => { 
       event.preventDefault(); 
       const form = new FormData(event.target); 
       try { 
         await api("/books", { 
           method: "POST",
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 164 ---
                           static/js/books.js (4/4)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
           json: { 
             title: form.get("title"), 
             author: form.get("author"), 
             isbn: form.get("isbn"), 
             copies_total: Number(form.get("copies")), 
           }, 
         }); 
         event.target.reset(); 
         showMessage("Book added."); 
         loadBooks(); 
       } catch (err) { 
         showMessage(err.message, true); 
       } 
     }); 
   } 
   loadBooks();
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 165 ---
                           static/js/loans.js (1/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   if (!getToken()) location.href = "/login.html"; 
   const rows = document.getElementById("loan-rows"); 
   function loanRow(l) { 
     const today = new Date().toISOString().slice(0, 10); 
     const overdue = !l.returned_on && l.due_on < today; 
     const status = l.returned_on ? `Returned ${l.returned_on}` : overdue ? "Overdue" : "On loan"; 
     const fine = l.fine ? ` · fine ₹${l.fine}` : ""; 
     return `<tr> 
       <td>${esc(l.book.title)}</td> 
       <td>${l.borrowed_on}</td> 
       <td>${l.due_on}</td> 
       <td class="${overdue ? "late" : ""}">${status}${fine}</td> 
       <td>${l.returned_on ? "" : `<button data-return-id="${l.id}">Return</button>`}</td> 
     </tr>`; 
   }
  Loads /loans/me. Return button calls /loans/{id}/return and shows the fine.
   VybeSchool · LibraryDesk

# --- PAGE 166 ---
                           static/js/loans.js (2/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   async function loadLoans() { 
     try { 
       const loans = await api("/loans/me"); 
       rows.innerHTML = loans.map(loanRow).join("") || '<tr><td colspan="5">No loans yet.</td></tr>'; 
     } catch (err) { 
       showMessage(err.message, true); 
     } 
   } 
   rows.addEventListener("click", async (event) => { 
     const id = event.target.dataset.returnId; 
     if (!id) return; 
     try { 
       const loan = await api(`/loans/${id}/return`, { method: "POST" }); 
       showMessage(loan.fine ? `Returned. Fine to pay: ₹${loan.fine}` : "Returned. Thank you!"); 
       loadLoans(); 
     } catch (err) { 
       showMessage(err.message, true); 
     } 
   });
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 167 ---
                           static/js/loans.js (3/3)
                                                                                                                                                    Not a cohort topic
Part 9 · Files
   loadLoans();
  Continued from the previous slide.
   VybeSchool · LibraryDesk

# --- PAGE 168 ---
Part 9 · Test
Try the site in the browser
   1 Run: uv run fastapi dev app/main.py and open http://127.0.0.1:8000
   2 You should see the book list. Search for clean.
   3 Sign up, log in, borrow a book, open My loans and return it.
   4 Log in as the librarian (email from .env) and add a book.
   5 Open /docs: the API is still there.
VybeSchool · LibraryDesk

# --- PAGE 169 ---

Cohort checkpoint · D11 · D12
Part 9 complete
   D11 HTTP: the browser sends the same requests as Swagger
   D12 FastAPI: StaticFiles serves HTML, CSS and JS
VybeSchool · LibraryDesk

# --- PAGE 170 ---
Part 10 · Day 4
Deploy the backend on 
Render
Beyond the cohort: GitHub, Render free tier and Neon

# --- PAGE 171 ---
Part 10 · Flow
How the pieces connect
   1 Your laptop: code, then git push to GitHub.
   2 Render: pulls the code from GitHub, installs packages, starts uvicorn.
   3 Neon: the database. Render reaches it with DATABASE_URL.
   4 Users open the Render URL: the pages and the API come from one service.
   5 Everything is on free plans.
VybeSchool · LibraryDesk

# --- PAGE 172 ---
                                   Create requirements.txt from uv
                                                                                                                                                        Beyond cohort
Part 10 · Prepare
                                                                                                                   Render's default build uses pip.
   uv export --no-dev --no-hashes --no-emit-project -o requirements.txt
                                                                                                                   requirements.txt is generated from uv.lock.
                                                                                                                   Run it again whenever you add a package.
   VybeSchool · LibraryDesk

# --- PAGE 173 ---
                                   Push to GitHub
                                                                                                                                                              Cohort D9
Part 10 · Prepare
                                                                                                                   The repo can be private.
   git add . 
   git commit -m "Prepare for deploy" 
   # create an empty repo on github.com first, then:  Check that .env is NOT in the repo.
   git remote add origin https://github.com/YOUR-NAME/librarydesk.git 
   git push -u origin main
                                                                                                                   Branch may be master on older Git: use git 
                                                                                                                   branch -M main.
   VybeSchool · LibraryDesk

# --- PAGE 174 ---
Part 10 · Render
Render web service settings
  Setting Value
  Source Your GitHub repo
  Instance type Free
  Build command pip install -r requirements.txt
  Start command uvicorn app.main:app --host 0.0.0.0 --port $PORT
  Health check path /health
VybeSchool · LibraryDesk

# --- PAGE 175 ---
Part 10 · Render
Environment variables on Render
  Name Value
  DATABASE_URL The Neon connection string
  SECRET_KEY A NEW 64-character key, not the one on your laptop
  LIBRARIAN_PASSWORD A strong password
  PYTHON_VERSION Match your .python-version (check Render docs for the exact setting)
VybeSchool · LibraryDesk

# --- PAGE 176 ---
                            Seed the live database
                                                                                                                                                             Cohort D18
Part 10 · Data
                                                                                                                   Render does not run these for us.
   # your laptop's .env already points at the same Neon database 
   uv run alembic upgrade head 
   uv run python -m app.seed Run them from your laptop against Neon.
                                                                                                                   Both are safe to run again.
   VybeSchool · LibraryDesk

# --- PAGE 177 ---
Part 10 · Troubleshooting
When something goes wrong
  Symptom Cause Fix
  First page takes about a minute Free service woke from idle Normal. Wait.
  Build failed Package missing in requirements.txt Re-run uv export, push
  Field required in logs Environment variable missing Add it on Render
  500 on every database call Wrong DATABASE_URL Re-copy from Neon
  Pages 404 static folder not pushed Check it is in Git
  Data vanished Used SQLite on Render Use Neon, not a file
VybeSchool · LibraryDesk

# --- PAGE 178 ---

Cohort checkpoint · Beyond cohort
Part 10 complete
   D9 Git: pushing the project to GitHub
   D6 Settings: environment variables in production
   D16 Postgres: one Neon database for local and live
VybeSchool · LibraryDesk

# --- PAGE 179 ---
Part 11 · Wrap-up
What we built and what is 
next
Topic map, mistakes, stretch goals and Project 2

# --- PAGE 180 ---
Wrap-up · Topic map
Cohort days to project files (D1 to D12)
  Day Topic Where it appears
  D1 Setup and syntax uv project, .venv
  D2 Functions calculate_fine, get_book_or_404
  D3 Data structures BOOKS list of tuples
  D4 OOP Model classes, Base
  D5 Modules and errors app package, HTTPException
  D6 Files and JSON .env, Settings
  D7 Decorators and typing @router.get, Mapped types
  D8 pytest tests folder
  D9 Git and quality Commits, .gitignore
  D11 HTTP and REST Routes, status codes
  D12 FastAPI basics Routers, /docs
VybeSchool · LibraryDesk

# --- PAGE 181 ---
Wrap-up · Topic map
Cohort days to project files (D13 to D25)
  Day Topic Where it appears
  D13 Pydantic schemas.py
  D14 Dependencies get_db, get_current_user
  D15 CRUD project books router
  D16 SQL and Postgres Neon, keys, unique
  D17 SQLAlchemy models.py, queries
  D18 Migrations Alembic
  D19 Transactions and indexes borrow_book, index=True
  D20 Redis and NoSQL Stretch goal, not used
  D21 Auth and JWT security.py, auth router
  D22 RBAC and security require_librarian, hashing
  D23 Clean architecture services layer
  D24 API testing TestClient tests
  D25 Background jobs Stretch goal, not used
VybeSchool · LibraryDesk

# --- PAGE 182 ---
Wrap-up · Mistakes
Mistakes to avoid next time
   1 Committing .env or a real password.
   2 Short SECRET_KEY (use 32 bytes or more).
   3 Changing a model and forgetting the migration.
   4 Putting business rules in the route instead of the service.
   5 Letting the client choose its own role.
   6 Using == None instead of is_(None) in SQLAlchemy.
   7 Running Python files directly instead of python -m app.seed.
VybeSchool · LibraryDesk

# --- PAGE 183 ---
Wrap-up · Stretch goals
Stretch goals for fast learners
   1 Cache the book list in Redis (D20).
   2 Background task that lists overdue loans every day (D25).
   3 Reservations: queue when no copies are available.
   4 Rate limit the login route.
   5 Page metadata: total count and next page link.
   6 Make routes async with an async driver (D10).
VybeSchool · LibraryDesk

# --- PAGE 184 ---
Wrap-up · Next
Project 2: built with Claude Code
   1 Same stack, same free tier, same Render and Neon setup.
   2 This time Claude Code writes most of the code and you review it.
   3 Idea from the syllabus: SeatSync, trimmed to what fits the free tier.
   4 Skill to practise: read the code, test it, and reject what is wrong.
   5 Details next session.
VybeSchool · LibraryDesk
