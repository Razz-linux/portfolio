# Raj Aich — Portfolio (Flask)

A Python/Flask version of the portfolio site. All resume content lives in
`app.py` as plain Python data (dicts and lists) — edit that file to update
the site, no HTML editing required.

## Project structure

```
portfolio-flask/
├── app.py                  # Flask app + all resume content
├── requirements.txt
├── templates/
│   └── index.html          # Jinja2 template (renders app.py's data)
└── static/
    ├── css/style.css        # All styling
    ├── js/                  # (empty, reserved for future JS)
    └── img/profile.jpg      # Your photo
```

## Run it locally

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000 in your browser.

## Editing content

Open `app.py` — everything (name, contact links, skills, projects,
certifications, strengths, interests) is defined near the top of the file
as Python variables (`PROFILE`, `SKILLS`, `PROJECTS`, etc.). Change the
values and refresh the page (Flask's debug mode auto-reloads).

To swap the photo, replace `static/img/profile.jpg` with a new image of
the same name (or update `PROFILE["photo"]` in `app.py`).

## Deploying

### Render (free tier, easiest)
1. Push this folder to a GitHub repo.
2. Go to [render.com](https://render.com) → New → Web Service → connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Add `gunicorn` to `requirements.txt` first (`pip install gunicorn` and add
   the line, or just add `gunicorn==22.0.0`).

### PythonAnywhere (free tier, Flask-friendly)
1. Upload the folder via their file browser or `git clone`.
2. Create a new web app, choose Flask, point it at `app.py`.
3. Reload — done.

### Railway / Fly.io
Both auto-detect Flask apps. Push to GitHub, connect the repo, and set the
start command to `gunicorn app:app` (add `gunicorn` to requirements.txt).

Note: `app.run(debug=True)` in `app.py` is for local development only —
production platforms use `gunicorn` (or similar) to serve the app instead.
