<h1 align="center">Directory Hierarchy</h1>

```md
cosmic-db/
├── bins/                   # Helper scripts, 3rd vendor binaries, etc
├── cores/                  # Central backend logic, database engine, configs and OpenAPI tags
├── docker/                 # Containerization resources and orchestration files
│   ├── fastapi/            # FastAPI service Dockerfile
│   ├── pgadmin/            # pgAdmin Dockerfile, secrets and non-sensitive configs
│   └── postgresql/         # PostgreSQL Dockerfile and secrets
├── docs/                   # Repository conventions
├── examples/               # Template files and default values for rapid environment setup
├── fixtures/               # Reusable seed data: datas/ (setup) and tests/ (demos/tests)
├── interfaces/             # Shared contracts (abstract validators and service APIs)
├── libraries/              # In-repo libraries (e.g. the l337 immutable-field matcher)
├── migrations/             # Alembic database migration scripts and utilities
│   ├── utils/              # Shell scripts for running migrations automatically on container startup
│   ├── initials/           # One revision per table and per essential-data fixture
│   ├── demos/              # Optional demo/test data revisions (see demo-alembic.ini)
│   ├── initial-alembic.ini # Baseline Alembic config (migration locations and logging)
│   ├── demo-alembic.ini    # Optional Alembic config for demo/test data (own version table)
│   └── README.md           # Migration workflow, revision layout, and demo data
├── models/                 # SQLModel and Pydantic models (multiple-models pattern)
│   ├── bases/              # SQLModel base classes inherited by table and data models
│   ├── datas/              # Pydantic models for request validation and API responses
│   ├── filters/            # Query filter models for special endpoints
│   ├── responses/          # Pydantic response wrapper models returned to API clients
│   ├── schemas/            # Pydantic validation for JSONB column contents
│   └── tables/             # SQLModel ORM table definitions mapped to PostgreSQL database tables
├── routers/                # CoSMIC BE HTTP surface
│   ├── apis/               # Requests to CoSMIC BE's API endpoints goes here
│   └── regulars/           # Requests to CoSMIC BE's non-API endpoints goes here
├── tests/                  # Test placeholders (units/, integrations/, applications/, e2e/)
├── utils/                  # Helper functions and shared utility scripts
├── .dockerignore           # Files excluded from Docker builds
├── .gitattributes          # Git configuration for path attributes
├── .gitignore              # Files excluded from version control
├── .python-version         # Pinned Python version for the project (beneficial to `uv` only)
├── CONTRIBUTING.md         # Guidelines for project contributors
├── LICENSE                 # Project licensing information (MIT)
├── README.md               # This's what you're seeing right now
├── __init__.py             # Package initialisation (import paths and relative imports)
├── compose.yaml            # Docker Compose specification for orchestrating all BE-only services
├── main.py                 # Primary entry point for FastAPI application
├── pyproject.toml          # Project metadata and dependency definitions
└── uv.lock                 # Pinned dependency lockfile via `uv`
```

---
# Quick Start

Before setting up, decide which one is the correct purpose when you get to this modular repository:

> [!NOTE]
> The rest of this guide covers **Purpose 1**. For **Purpose 2**, refer to the
> setup instructions in [cosmic-docker repository](https://github.com/TheOpenSI/cosmic-docker)

1. **Module-only**: you are working on this part of the project in isolation (e.g., only CoSMIC BE).
2. **Full-stack**: you need an end-to-end test run across all services (**Front-end** &rarr; **Back-end** &rarr; **CoSMIC**).

Next, ensure you have the appropriate tools installed depending on your chosen execution method. This guide supports:

- **Native setup** (running **CoSMIC BE** directly on your machine)
- **Docker setup** (running **CoSMIC BE** in isolated containers)


| **Tool**   | **Docker Setup**                       | **Native Setup**                               |
| ---------- | -------------------------------------- | ---------------------------------------------- |
| Docker     | $\textcolor{green}{\text{Mandatory}}$  | $\textcolor{red}{\text{Not required}}$         |
| Python     | $\textcolor{red}{\text{Not required}}$ | $\textcolor{green}{\text{Mandatory (v3.14+)}}$ |
| uv         | $\textcolor{red}{\text{Not required}}$ | $\textcolor{green}{\text{Mandatory (latest)}}$ |
| PostgreSQL | $\textcolor{red}{\text{Not required}}$ | $\textcolor{green}{\text{Mandatory (v18+)}}$   |
| pgAdmin    | $\textcolor{red}{\text{Not required}}$ | $\textcolor{yellow}{\text{Optional}}$          |


Then, start by cloning the repository using your preferred method:

```bash
# Linux/MacOS
git clone https://github.com/TheOpenSI/cosmic-db.git    # Using HTTPS (recommended for most users)
git clone git@github.com:TheOpenSI/cosmic-db.git        # Using SSH (recommended if you've SSH keys configured)
```
```ps1
# Windows
git clone https://github.com/TheOpenSI/cosmic-db.git    # Using HTTPS (recommended for most users)
git clone git@github.com:TheOpenSI/cosmic-db.git        # Using SSH (recommended if you've SSH keys configured)
```

Once cloned, navigate to the project root directory:

```bash
# Linux/MacOS
cd cosmic-db/
```
```ps1
# Windows
Set-Location cosmic-db\
```

---
# Understanding Configuration Setup

Our backend expects configuration files to be organised in specific locations depending on your chosen setup method. Understanding this structure will help you prepare the environment correctly.

> [!TIP]
> You can follow the instructions below to understand what these 2 scripts will
> do, or simply run it to automatically configure your environment for running
> database micro-service as a Docker container.

```bash
# Linux/MacOS
./bins/setup.sh
```
```ps1
# Windows
.\bins\setup.ps1
```

## Docker Configuration

Create the necessary directories first:

```bash
# Linux/MacOS
mkdir -p docker/postgresql/secrets docker/pgadmin/{secrets,configs}
```
```ps1
# Windows
New-Item -Type Directory -Force -Path .\docker\postgresql\secrets
New-Item -Type Directory -Force -Path .\docker\pgadmin\secrets
New-Item -Type Directory -Force -Path .\docker\pgadmin\configs
```

Then, copy the following files from the `examples/` directory to the following location:

> [!IMPORTANT]
> Remove `.example` suffix from each filename.

1. **Backend service**:
- `examples/cosmic_*.example.env` &rarr; `cores/cosmic_*.env` (contains core application environment variables).

2. **PostgreSQL service**:
- `examples/postgres_*.example.txt` &rarr; `docker/postgresql/secrets/postgres_*.txt` (contains PostgreSQL database credentials and configuration files).

3. **pgAdmin service**:
- `examples/pgadmin_*.example.txt` &rarr; `docker/pgadmin/secrets/pgadmin_*.txt` (contains pgAdmin credentials and authentication files).
- `examples/pgadmin_*.example.json` &rarr; `docker/pgadmin/configs/pgadmin_*.json` (contains pgAdmin server definitions and non-sensitive configuration).

> [!TIP]
> Before finalising these files, review and adjust default values (Keep default setting if you're unsure about whether or not to modify it):
> - Password
> - Username
> - Port
> - Etc

## Native Configuration

> [!TIP]
> The `.env` file approach is recommended as it keeps your configuration
> organised and prevents accidentally committing secrets to version control.
> Make sure to add `.env` to your `.gitignore` file.

### **Option 1: Create a `.env` file in the `cores/` directory**

First, copy the `examples/cosmic_*.example.env` file to the correct location:

```bash
 # Linux/MacOS
cp ../examples/cosmic_*.example.env ./cores/cosmic_*.env
```
```ps1
# Windows
Copy-Item -Path ..\examples\cosmic_*.example.env -Destination .\cores\cosmic_*.env
```

Then, edit the `cores/cosmic_*.env` file to set your desired configuration values.

### **Option 2: Set environment variables directly in your shell**

Alternatively, export variables directly before running the application:

```bash
# Linux/MacOS
export DB_DIALECT=postgresql
export DB_DRIVER=psycopg
export DB_USER=postgres
export DB_PASSWORD=""
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=postgres
export OPENAI_API_KEY=
```
```ps1
# Windows
$env:DB_DIALECT="postgresql"
$env:DB_DRIVER="psycopg"
$env:DB_USER="postgres"
$env:DB_PASSWORD=""
$env:DB_HOST="localhost"
$env:DB_PORT="5432"
$env:DB_NAME="postgres"
$env:OPENAI_API_KEY=
```

---
# Database Migrations

Schema and seed data are managed with Alembic. From `cosmic-db/`, run:

```bash
# Linux/MacOS
.venv/bin/alembic -c migrations/initial-alembic.ini upgrade head
```
```ps1
# Windows
.venv/Scripts/alembic -c migrations/initial-alembic.ini upgrade head
```

See [`migrations/README.md`](migrations/README.md) for the full workflow, revision layout, demo/test data seeding, and `-x` options.

---
# Setup & Execution

> [!TIP]
> Docker provides an isolated environment where all services run in containers.
> This approach is recommended if you want to avoid installing PostgreSQL and
> other dependencies directly on your machine.

## Docker Setup

> [!NOTE]
> It's possible to run Docker in rootless mode on Linux. However, the way to set
> it up is different on each Linux distros. Please refer to [this](https://docs.docker.com/engine/install) and [this](https://docs.docker.com/engine/security/rootless/)
> (all sourced from Docker documentation) to choose the one that fits for your
> current Linux distro.

Before you begin, ensure you have **Docker** & **Docker Compose** installed on your system. These are required to run the platform:

1. [**Docker**](https://docs.docker.com/get-docker/)
2. [**Docker Compose**](https://docs.docker.com/compose/install/)

### **1. Starting Docker Services**

From the project root directory, ensure you've completed the steps in the [Docker Configuration](#docker-configuration) section above. Then start all the service using the Docker Compose file:

```bash
# Linux/MacOS
docker compose up --build -d # Refer to NOTE if running on rootless mode
```
```ps1
# Windows
docker compose up --build -d # Docker run through lightweight Linux VM on Windows so it's rootless by default
```

### **2. Customizing Data Mounts**

By default, Postgres and pgAdmin data are stored in Docker named volumes. To
bind-mount them from host directories instead, create a `compose.override.yaml`
next to `compose.yaml`:

```yaml
services:
  database:
    volumes:
      - type: bind
        source: /path/to/postgresql/data
        target: /var/lib/postgresql

  database-gui:
    volumes:
      - type: bind
        source: /path/to/pgadmin/data
        target: /var/lib/pgadmin
```

Compose loads this override automatically when starting from `cosmic-db`
(`docker compose up --build -d`).

> [!NOTE]
> When starting the unified stack from
> [cosmic-docker](https://github.com/TheOpenSI/cosmic-docker), apply the same
> override through `cosmic-docker` (its own `compose.override.yaml` or
> `include`), since the unified stack only includes `compose.yaml`.

### **3. Verifying Docker Services**

Once the containers are running, you can verify that all services are working correctly by these way:

1. **FastAPI**: [localhost:3000/docs](http://localhost:3000/docs)
2. **pgAdmin**: [localhost:5050](http://localhost:5050) **(use credentials from `docker/pgadmin/secrets/pgadmin_*.txt`, and `PGADMIN_DEFAULT_EMAIL` environment value in compose file)**
3. **PostgreSQL**:
- We disabled direct access by default as this's totally viewable from **pgAdmin**. However, you can still do it by typing this in your terminal:

```bash
# Linux/MacOS
docker exec cosmic-postgres psql -U demo # Refer to NOTE if running on rootless mode
```
```ps1
# Windows
docker exec cosmic-postgres psql -U demo # Docker run through lightweight Linux VM on Windows so it's rootless by default
```

or go to **Docker Desktop**, search for `cosmic-postgres` service under `opensi-cosmic` top-level service, click on it then click on **Terminal** icon on the near top right corner.

If the connection is successful, you'll see the PostgreSQL prompt, which looks like this:

```
psql (18.3)
Type "help" for help.

postgres=#
```

The version number and exact format may vary depending on your PostgreSQL installation, but the prompt indicates a successful connection.

## Native Setup

Before you begin, ensure you have `python (v3.14+)`, `uv`, and `PostgreSQL (v18+)` running on your system:

```bash
# Linux/MacOS
python --version
uv --version
psql --version
```
```ps1
# Windows
py --version
uv --version
psql --version
```

### **1. Installing Dependencies**

Our backend uses **Python (v3.14+)** with the `uv` package manager for dependency management. Once **PostgreSQL (v18+)** is running and you're in the project root directory (`cosmic-db/`), install the project's Python dependencies:

```bash
# Linux/MacOS
uv sync --frozen --no-cache
```
```ps1
# Windows
uv sync --frozen --no-cache
```

### **2. Starting Backend Server**

After dependencies are installed, ensure you've completed the steps from the [Native Configuration](#native-configuration) section above. Then, start the FastAPI development server:

```bash
# Linux/MacOS
uv run fastapi dev
```
```ps1
# Windows
uv run fastapi dev
```

### **3. Verifying Native Setup**

You can now verify that the backend is running correctly by these way:

1. **FastAPI**: [localhost:8000/docs](http://localhost:8000/docs)
2. **pgAdmin**:
- On `Windows/MacOS`, search for and open the **pgAdmin 4** application from your applications menu.
- On `Linux`, search for pgAdmin or type `pgadmin4` in your terminal to start the application.
- Default credentials on all OS environment are:

```txt
Host:       postgres
Username:   postgres
Password:   none, unless you set it explicitly during installation setup
Database:   postgres
```

3. **PostgreSQL**:
- We disabled direct access by default as this's totally viewable from **pgAdmin**. However, you can still do it by typing this in your terminal:

```bash
psql -U postgres # Linux/MacOS
```
```ps1
psql -U postgres # Windows
```

If the connection is successful, you'll see the PostgreSQL prompt, which looks like this:

```
psql (18.3)
Type "help" for help.

postgres=#
```

The version number and exact format may vary depending on your PostgreSQL installation, but the prompt indicates a successful connection.

---
# Debugging

This repository supports a `debugpy` debug session from VS Code. Uncomment the `Debugging` block in `cores/api.py`, start the containers, and attach with the **Attach `debugpy` to CoSMIC Docker container** launch configuration. See the [debug session guide](docs/DEBUG.md) for the full walkthrough.

---
# Conventions

This repository follows the shared [EditorConfig conventions](docs/conventions/EDITORCONFIG.md). See the [live documentation](https://github.com/TheOpenSI/cosmic-docs/blob/main/docs/06-development/editorconfig.md) for the rules and editor setup. Commits follow the shared [Git commit conventions](docs/conventions/GIT.md).