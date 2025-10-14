# Design Rationale

## Choises of API Design and database schema

The API design is based on the requirements of the original task, preserving endpoint names. Additional query params were added in GET endpoints for multiple data in order to allow pagination. Internally, a service layer architecture was used in directory and file organization to allow a balance between readability and scaling of services.
The database is designed with only a few fields and includes audit fields to check date and user that created and updated that record. It is also designed in order to relate users with a project, tasks with a project and users, and to have a manager user per project.

## Optimizations

1. Added indexes on frequently searched fields
2. Connection pooling was implemented to reuse database connections
3. Simple response caching that stores GET request results in memory for 60 seconds to avoid redundant database queries
4. Added pagination that can be used apart from bringing all data
5. Custom validation using Marshmallow schemas that validates field existence, missing fields, and if user or project exists when applicable
6. Use of commit rollback to allow atomic transactions

# Setup

## Requirements

- Python 3.12.11
- pip (Python package manager)

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd project-management-system
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

source venv/bin/activate
```

### 3. Configure environment variables

Copy the example environment file and configure it:

```bash
cp .env.example .env
```

Edit `.env` to set your configuration:
- `DATABASE_URL`: Database connection string (default: SQLite)

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python wsgi.py
```

The API will be available at `http://localhost:5000`


## Postman

You can check the `Project Management System API.postman_collection.json` postman collection to test all endpoints


## Generate API Documentation

The project uses Sphinx to auto-generate documentation from code docstrings:

```bash
cd docs
python -m sphinx -b html . _build
```

Then open `docs/_build/index.html` in your browser to view the complete API documentation.

## Run Tests

To run the test suite:

```bash
pytest
```

## Database

The application uses SQLite by default (`project_management.db`). The database is automatically created on first run.
