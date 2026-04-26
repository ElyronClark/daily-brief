# Daily Brief

A CLI tool that prints a morning summary with live weather and top news headline.

## Usage

```bash
python3 daily_brief.py #defaults to Madrid
python3 daily_brief.py London #any city name
```

## Setup

1. Clone the repo
2. Create a virtual environment: `python3 -m venv venv`
3. Activiate it: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file with your NewsAPI key: NEWS_API_KEY=your_key_here
6. Run: `python3 daily_brief.py`

## Stack
- Python 3
- NewsAPI — top headlines
- Open-Meteo API — weather (no key required)
