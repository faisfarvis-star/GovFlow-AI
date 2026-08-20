# GovFlow AI

**Smart Public Complaint Routing and Tracking System for Sri Lanka**

GovFlow AI is a centralized public complaint management platform. Citizens submit
complaints (electricity, water supply, public transport, consumer affairs, municipal
services, and more), and the system automatically classifies each complaint, assigns a
priority, and routes it to the responsible government department. Citizens can track
progress, while department officers and administrators manage complaints through
role-based dashboards.

> **Project status:** Foundation + database layer done. Authentication, complaint
> submission, classification, routing, and dashboards will be added incrementally
> in later phases.

---

## Features (Roadmap)

- **Automated complaint classification** - rule-based engine identifies the complaint category
- **Automated department routing** - complaints are routed to the correct authority
- **Priority determination** - low / medium / high / urgent
- **Unique tracking numbers** - every complaint is traceable end-to-end
- **Role-based access control** - citizens, department officers, system administrators
- **Complaint lifecycle tracking** - submitted, under review, assigned, in progress,
  resolved, rejected, closed
- **Dashboard analytics** - statistics for administrators
- **AI-assisted analysis (later phase)** - Gemini API for summarization, category and
  priority suggestions (assists only; humans make final decisions)

---

## Technology Stack

| Layer      | Technology                    |
|------------|-------------------------------|
| Frontend   | HTML5, CSS3, JavaScript, Bootstrap 5 |
| Backend    | Python, Flask                 |
| Database   | MySQL                         |
| Automation | Rule-based classification (AI-assisted in later phases) |

---

## Project Structure

```
v1/
├── app.py               # Application entry point (application factory)
├── config.py            # Configuration (reads from environment variables)
├── extensions.py        # Shared Flask extensions (SQLAlchemy, Migrate)
├── models.py            # Database models (users, departments, complaints)
├── seed.py              # Seed data (initial departments)
├── commands.py          # Flask CLI commands (e.g. `flask seed`)
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment configuration
├── .gitignore
├── README.md
├── migrations/          # Alembic / Flask-Migrate migrations
├── templates/           # Jinja2 templates
│   └── index.html       # Starter homepage
└── static/              # Static assets
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/faisfarvis-star/GovFlow-AI.git
cd GovFlow-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- Windows (PowerShell): `venv\Scripts\Activate.ps1`
- Windows (cmd): `venv\Scripts\activate.bat`
- macOS / Linux: `source venv/bin/activate`

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and set `SECRET_KEY` to a long random string, plus your MySQL
credentials (see [Configuration](#configuration)).

### 5. Run the application

```bash
python app.py
```

Then open <http://127.0.0.1:5000> - you should see the GovFlow AI starter homepage.

---

## MySQL Setup

GovFlow AI uses MySQL as its production database.

1. Install and start MySQL 8 on your machine.
2. Create the database (e.g. `govflow`):

   ```sql
   CREATE DATABASE govflow CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

3. Create a dedicated user (optional but recommended):

   ```sql
   CREATE USER 'govflow'@'localhost' IDENTIFIED BY 'your-strong-password';
   GRANT ALL PRIVILEGES ON govflow.* TO 'govflow'@'localhost';
   FLUSH PRIVILEGES;
   ```

4. Point GovFlow AI at it via environment variables (see below).

---

## Configuration

Configuration is managed through environment variables (see `.env.example`):

| Variable        | Purpose                                          | Default          |
|-----------------|--------------------------------------------------|------------------|
| `SECRET_KEY`    | Flask secret key (set a strong value!)           | dev placeholder  |
| `FLASK_DEBUG`   | Enable/disable debug mode (`1`/`0`)              | `1`              |
| `HOST`          | Bind host                                        | `127.0.0.1`      |
| `PORT`          | Bind port                                        | `5000`           |
| `DB_HOST`       | MySQL host                                       | `127.0.0.1`      |
| `DB_PORT`       | MySQL port                                       | `3306`           |
| `DB_NAME`       | MySQL database name                              | `govflow`        |
| `DB_USER`       | MySQL username                                   | `root`           |
| `DB_PASSWORD`   | MySQL password                                   | *(empty)*        |
| `DATABASE_URL`  | Optional full connection string override         | *(unset)*        |

`DATABASE_URL`, when set, overrides the individual `DB_*` variables. This is
handy for remote databases or local development against SQLite:

```bash
DATABASE_URL=sqlite:///govflow_dev.db
```

**Security note:** never commit `.env` or real credentials. Use environment
variables for all secrets (passwords, database credentials, API keys).

---

## Database Initialization & Migrations

Migrations use Flask-Migrate (Alembic). Initialize and apply the schema:

```bash
flask --app app db init      # one-time setup (already committed in this repo)
flask --app app db migrate   # generate a new migration from model changes
flask --app app db upgrade   # apply migrations to the database
```

After changing models, run `flask --app app db migrate -m "describe change"` and
then `flask --app app db upgrade`. Commit the generated migration file.

---

## Seed Data

Seed the initial reference data (departments):

```bash
flask --app app seed
```

This inserts the five default departments (Electricity, Water Supply, Public
Transport, Consumer Affairs, Municipal / Local Authority Services) if they do
not already exist.

---

## Data Model

| Table                      | Purpose                                   |
|----------------------------|-------------------------------------------|
| `users`                    | Citizens, officers and admins             |
| `departments`              | Government departments for routing        |
| `complaint_categories`     | Categories mapped to departments (routing)|
| `complaints`               | Core complaint records                    |
| `complaint_status_history` | Auditable status-change trail             |

Passwords are stored as hashes only (`set_password` / `check_password` helpers
are already on the `User` model). Statuses (`submitted` … `closed`) and
priorities (`low` … `urgent`) are stored as clean enum values.

---

## License

Final-year academic project. Not licensed for production use.