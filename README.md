# fec-lite

Tiny FEC API wrapper + CLI to explore committees and filings.
You need an API key: https://api.open.fec.gov/

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
export FEC_API_KEY=your_key
fec search-committees "ActBlue"
```
