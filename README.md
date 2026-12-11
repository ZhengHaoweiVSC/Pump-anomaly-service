# Pump-anomaly-service
Innovative Technology tech assessment

## Run (Python 3.10+)
    python3 -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    python -m pip install -r requirements.txt
    python -m uvicorn app:app

Open http://127.0.0.1:8000/docs to try it. Run the tests with `python -m pytest`.

## How the requirements are met
- `POST /predict` returns `sensor_id`, `anomaly` and `score`.
- `GET /health` returns `{"status": "ok"}`.
- Bad input (missing fields, wrong types, out-of-range or non-finite values) gets a 422 error naming the field.
- Tests check the eight reference examples (scores within 0.0001).

## Changes to Sam's code, and why
- Feature order now comes from the params file. The code had temperature and vibration swapped.
- The params file is found next to the code, as Sam's path only existed on Sam's machine.
- Removed the `print`.
- Added input validation, so bad readings are not scored.

## Assumptions
- Input limits are guesses, not equipment specs.
- A score exactly at the threshold is not an anomaly (as in Sam's code).
- Extra fields in a reading are ignored.

## Questions for Sam
- What are the real valid ranges for each sensor?

## Next
Logging, model version in the response, startup check of the params file,
Dockerfile, pinned dependencies.