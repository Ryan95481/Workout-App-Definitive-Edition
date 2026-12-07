# Running the backend

Always use the virtual environment in `backend/.venv`. It's the one with `httpx`, `fastapi` and `uvicorn` installed. The system Python and the root `.venv` will fail with `No module named 'httpx'`.

## In the terminal

```bash
cd backend
source .venv/bin/activate   # prompt should now show (.venv)
python exercisedb.py
```

Run it without activating:

```bash
backend/.venv/bin/python backend/exercisedb.py
```

When you're done, type `deactivate`.

## In VS Code (▶ Run button)

`Cmd+Shift+P` → **Python: Select Interpreter** → pick `backend/.venv/bin/python`.

## Installing packages

With the venv activated:

```bash
pip install -r requirements.txt
```
