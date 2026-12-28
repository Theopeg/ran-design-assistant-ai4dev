# RAN Design Assistant

An assistant for mobile network engineers. It answers questions about base
stations in plain words, and checks their designs against 6 design rules.

All the data is synthetic: 25 made-up stations, 6 of them with planted errors.

## How it works

1. The LLM reads the question and picks a tool: search or rule check.
2. Python runs the tool. It finds, counts and checks. The LLM does not.
3. The LLM explains the result in plain words.

It never changes a design. It only reads and reports.

## Run it

You need Python 3.13 and an Anthropic API key.

```
git clone https://github.com/Theopeg/ran-design-assistant-ai4dev.git
cd ran-design-assistant-ai4dev
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a file named `.env` with your key:

```
ANTHROPIC_API_KEY=your-key-here
```

Start the API and open http://127.0.0.1:8000/docs

```
python -m uvicorn app.main:app --reload
```

## Example

`POST /ask` with `{"question": "Έλεγξε το ST-12"}` answers:

> Ο σταθμός ST-12 βρέθηκε και έχει 1 παράβαση. Στο κελί 2 η κλίση (tilt)
> είναι 15,0°, ενώ το επιτρεπτό όριο είναι 0-12°. Η σοβαρότητα είναι υψηλή.

`GET /check/ST-12` runs the same rules without the LLM, for free.

## Tests

```
python -m pytest
python -m tests.score_rules
```