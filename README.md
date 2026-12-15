# Yanmon 30th Bidding

A small Python website. Opening the page shows a button. Clicking it plays `static/audio/clip.mp3`.

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000

Replace `static/audio/clip.mp3` with the clip you want guests to hear. Keep the filename, or change `AUDIO_FILE` in `app.py`.

## Run online

GitHub stores this project. A Python site also needs a host that keeps `python app.py` running. [Render](https://render.com) can do that from this repository:

1. Create a new Web Service and connect this repo.
2. Build command: `pip install -r requirements.txt`
3. Start command: `python app.py`

The included `Procfile` uses the same start command. Render sets `PORT` automatically, and `app.py` listens on that port.
