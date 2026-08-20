# GovFlow AI

**Smart Public Complaint Routing and Tracking System for Sri Lanka**

GovFlow AI is a centralized public complaint management platform. Citizens submit
complaints (electricity, water supply, public transport, consumer affairs, municipal
services, and more), and the system automatically classifies each complaint, assigns a
priority, and routes it to the responsible government department. Citizens can track
progress, while department officers and administrators manage complaints through
role-based dashboards.

> **Project status:** Foundation phase - project scaffolding only. Authentication,
> complaint submission, classification, routing, and dashboards will be added
> incrementally in later phases.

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
├── app.py               # Application entry point
├── config.py            # Configuration (reads from environment variables)
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment configuration
├── .gitignore
├── README.md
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

Edit `.env` and set `SECRET_KEY` to a long random string.

### 5. Run the application

```bash
python app.py
```

Then open <http://127.0.0.1:5000> - you should see the GovFlow AI starter homepage.

---

## Configuration

Configuration is managed through environment variables (see `.env.example`):

| Variable     | Purpose                                        | Default            |
|--------------|------------------------------------------------|--------------------|
| `SECRET_KEY` | Flask secret key (set a strong value!)         | dev placeholder    |
| `FLASK_DEBUG`| Enable/disable debug mode (`1`/`0`)            | `1`                |
| `HOST`       | Bind host                                      | `127.0.0.1`        |
| `PORT`       | Bind port                                      | `5000`             |

**Security note:** never commit `.env` or real credentials. Use environment variables
for all secrets (passwords, database credentials, API keys).

---

## License

Final-year academic project. Not licensed for production use.