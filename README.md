# Email Automation — Playwright + Python + BDD + POM

End-to-end test for sending an email via Roundcube webmail,
using **Cucumber (pytest-bdd)** and **Page Object Model**.

## Architecture

```
Playwright Test
     ↓
Roundcube UI (localhost:8081)    ← webmail client
     ↓ IMAP / SMTP
Greenmail (localhost:3025/3143)  ← local mail server
```

## Project Structure

```
email_bdd_pom/
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── conftest.py                          ← browser config + page fixtures
├── attachments/
│   └── test_attachment.txt             ← file attached in the test
├── pages/                              ← Page Object Model
│   ├── __init__.py
│   ├── base_page.py                    ← shared base class
│   ├── login_page.py                   ← login screen
│   ├── inbox_page.py                   ← inbox screen
│   ├── sent_page.py                    ← sent screen
│   └── compose_page.py                 ← compose window
└── tests/
    ├── __init__.py
    ├── features/
    │   └── send_email.feature          ← Gherkin scenario
    └── test_send_email.py              ← step definitions
```

## Setup

### 1. Start Docker stack

```cmd
docker-compose up -d
```

| URL                      | Service              |
|--------------------------|----------------------|
| http://localhost:8081    | Roundcube webmail UI |
| http://localhost:8080    | Greenmail API        |
| localhost:3025           | SMTP                 |
| localhost:3143           | IMAP                 |

### 2. Create virtual environment

```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```cmd
pip install -r requirements.txt
playwright install chromium
```

## Running the test

```cmd
pytest tests/test_send_email.py -v -s
```

note: login credentials are hardcoded, in a real life scenario I would access them through env vars.
