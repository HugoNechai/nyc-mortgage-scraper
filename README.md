# NYC Mortgage Data Scraper

Lightweight Python scraper for extracting structured mortgage-related records from the NYC Open Data API using document IDs provided in an Excel file.

Built as a demonstration of automation, data extraction, and reliable API handling.

---

## Features

- Reads document IDs directly from Excel  
- Automatically detects the correct column  
- Queries the NYC Open Data API  
- Skips empty responses safely  
- Exports clean structured data to CSV  
- Configurable request limits for safe execution  
- Production-style error handling  

---

## Tech Stack

- Python 3  
- Requests  
- Pandas  
- OpenPyXL  

---

## Project Structure

nyc_mortgage_scraper/
│
├── scraper.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md

---

## Installation

Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt


⸻

Usage

Place your Excel file in the project root and update the filename inside config.py if needed.

Run the scraper:

python scraper.py

The script will:
	1.	Load document IDs from Excel
	2.	Query the API
	3.	Skip empty records
	4.	Save results to:

mortgage_data.csv


⸻

Configuration

Edit config.py to control behavior:

MAX_IDS = 50
REQUEST_TIMEOUT = 20

MAX_IDS prevents extremely large runs during testing.
For production usage, increase this value as needed.

⸻

Notes
	•	Designed to handle real-world datasets where some IDs return no data.
	•	Built with stability and readability in mind.
	•	Can be easily extended for parallel requests or database export.

⸻

Disclaimer

This tool uses publicly available data from NYC Open Data and is intended for educational and automation demonstration purposes.

