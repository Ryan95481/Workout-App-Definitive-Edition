# Workout-App-Definitive-Edition
This is a workout app the is available for IOS and Android.

## Backend

FastAPI server that proxies [ExerciseDB](https://oss.exercisedb.dev/docs) with a 1-hour in-memory cache.

```sh
cd backend
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python main.py   # http://localhost:8000, interactive docs at /docs
```

Set `EXERCISEDB_API_URL` to use a different ExerciseDB instance.
