# Task Automation with Python

Simple project demonstrating three small automation tasks and a minimal frontend.

Run instructions (Windows PowerShell):

1. Create and activate a virtual environment:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the app:

```powershell
$env:FLASK_APP = 'app.py'; flask run
```

4. Open browser at `http://127.0.0.1:5000/` and use the UI.

Files of interest:

- `app.py` — Flask backend exposing the tasks
- `tasks/__init__.py` — implementations of the three tasks
- `templates/index.html`, `static/app.js`, `static/style.css` — frontend
- `sample_emails.txt` — sample input for email extraction
