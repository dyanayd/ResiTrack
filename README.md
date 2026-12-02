#ResiTrack

A Python-based visitor management web application built to replace manual paper registers in residential complexes and campuses. 

ResiTrack logs check-ins and check-outs on a clean, intuitive dashboard backed by a lightweight CSV database—featuring automatic color-coded stay alerts so security staff can spot overstays instantly with zero training.

## Key Features
* **Intuitive Web Dashboard:** Replaces clunky paper logbooks with clean pages for logging new visitors (`add_entry.html`) and monitoring active entries (`view_entries.html`).
* **Automatic Timestamps:** Uses Python's `datetime` module to accurately capture entry and exit dates and times.
* **Color-Coded Stay Alerts:** Automatically highlights visitor durations so security personnel can identify overstays at a glance.
* **Lightweight CSV Backend:** Stores all visitor logs in `resitrack_data.csv`—requiring no complex database setup while remaining easy to export and audit in Excel or Google Sheets.

## Tech Stack
* **Backend:** Python (`app.py`, `datetime`, `csv`)
* **Frontend:** HTML (`index.html`, `add_entry.html`, `view_entries.html`)
* **Storage:** CSV (`resitrack_data.csv`)

## Project Structure
* `app.py` — Main Python backend handling server routes, timestamps, and CSV operations.
* `index.html` — Main landing page and navigation dashboard.
* `add_entry.html` — Interface for logging visitor check-ins.
* `view_entries.html` — Dashboard displaying active visitors, check-outs, and color-coded stay alerts.
* `resitrack_data.csv` — Lightweight database storing visitor logs.

## How to Run Locally
1. Click the green **Code** button at the top of this page and select **Download ZIP**, then extract the folder.
2. Open your terminal or command prompt inside the extracted folder.
3. Run the application:
   ```bash
   python app.py
   ```
4. Open the local address shown in your terminal in any web browser to use ResiTrack.
