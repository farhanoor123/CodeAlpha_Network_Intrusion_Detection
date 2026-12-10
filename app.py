from flask import Flask, render_template
import pandas as pd
from detector import detect_threat

app = Flask(__name__)

@app.route('/')
def home():
    df = pd.read_csv("sample_data.csv")
    results = []

    for _, row in df.iterrows():
        event = row.to_dict()
        alerts = detect_threat(event)

        results.append({
            "device": event["device"],
            "alerts": alerts,
            "status": "Suspicious" if alerts else "Normal"
        })

    return render_template("index.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)