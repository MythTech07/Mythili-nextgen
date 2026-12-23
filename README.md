# ScrapMatch AI ♻️

**Intelligent Waste. Sustainable Future.**

ScrapMatch AI is a student-built circular-economy marketplace prototype that helps scrap sellers describe recyclable materials and discover potentially relevant buyers.

## Features
- Scrap listing form for sellers
- Transparent keyword-based material categorization
- Indicative value estimate (demo rates; not a live market quote)
- Buyer directory with material and location preferences
- Rule-based buyer matching with an explainable score
- Dashboard and listing history
- SQLite database created automatically

## Technology
- Python 3
- Flask
- SQLite
- HTML, CSS, Jinja templates

## Run locally (Windows 11)
1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. Extract this project folder.
3. Open the folder in VS Code or Command Prompt.
4. Create a virtual environment:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```
5. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
6. Start the app:
   ```powershell
   py app.py
   ```
7. Open `http://127.0.0.1:5000` in your browser.

## Demo workflow
- Open **Buyers** and review the sample buyer records.
- Add a scrap listing (try "cotton fabric waste" in Chennai).
- View the listing detail page to see suggested buyer matches.
- Add your own buyer records to test other categories and locations.

## Important project notes
This is a working MVP prototype. The material classifier is keyword/rule-based, not a trained AI model. The value estimate uses illustrative demo rates and must not be treated as a real quotation. Before a real deployment, add authentication, input security hardening, verified market pricing, privacy controls, tests, and a trained model evaluated on a labelled dataset.

## Suggested next improvements
- Add user authentication and seller/buyer roles
- Integrate a validated material-image classification model
- Add live, location-aware buyer discovery
- Add admin moderation and analytics
- Add automated tests and deployment configuration

## License
Educational project. Add a license only after deciding how you want others to reuse the code.
