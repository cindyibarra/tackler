# Task Tackler — Streamlit Preview

This small Streamlit app embeds the existing `taskl.html` file for quick preview without modifying it.

Requirements

- Python 3.8+
- Streamlit

Install dependencies (PowerShell):

```powershell
python -m pip install -r requirements.txt
```

Run the app (PowerShell):

```powershell
streamlit run .\app.py
```

Actions provided by the app:

- In-app HTML preview (reads `taskl.html` and embeds it)
- Button to open the standalone `taskl.html` in your default browser
- A small "Check HTML readable" button that verifies the file can be read

Notes

- The app reads `taskl.html` but does not modify it.
- If your HTML references external assets over the web (CDNs), your preview requires internet access.
