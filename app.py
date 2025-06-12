import os
from dotenv import load_dotenv
load_dotenv()
from flask import Flask, jsonify
import requests
from datetime import datetime, timedelta

app = Flask(__name__)

# You can bump this version as you release changes
APP_VERSION = os.getenv("APP_VERSION", "0.0.1")
PORT = os.getenv("PORT")
SENSEBOX_IDS = os.getenv("SENSEBOX_IDS", "").split(",")
print("PORT",PORT)
MAX_AGE_SECONDS = int(os.getenv("MAX_AGE_SECONDS", "3600"))
OPEN_SENSEMAP_BASE = os.getenv("OPEN_SENSEMAP_BASE", "https://api.opensensemap.org")
TIMEOUT = 10  # seconds for HTTP requests

@app.route("/version", methods=["GET"])
def version():
    return jsonify({"version": APP_VERSION}), 200

@app.route("/temperature", methods=["GET"])
def temperature():
    if not SENSEBOX_IDS:
        return jsonify({"error": "No senseBox IDs configured"}), 500

    temps = []
    cutoff = datetime.utcnow() - timedelta(seconds=MAX_AGE_SECONDS)

    for box_id in SENSEBOX_IDS:
        # Fetch box metadata
        try:
            resp = requests.get(f"{OPEN_SENSEMAP_BASE}/boxes/{box_id}", timeout=TIMEOUT)
            if resp.status_code != 200:
                app.logger.error("Box %s returned status %s: %r", box_id, resp.status_code, resp.text)
                continue
            box_data = resp.json()
        except Exception as e:
            app.logger.exception("Error fetching box %s: %s", box_id, e)
            continue

        sensors = box_data.get("sensors")
        if not isinstance(sensors, list):
            app.logger.error("Unexpected sensors format for box %s: %r", box_id, sensors)
            continue

        for s in sensors:
            if not isinstance(s, dict):
                app.logger.warning("Skipping non-dict sensor item for box %s: %r", box_id, s)
                continue
            title = s.get("title", "") or ""
            # match “temp” substring (covers “Temperatur” etc.)
            if "temp" not in title.lower():
                continue

            lm = s.get("lastMeasurement")
            if not isinstance(lm, dict):
                app.logger.warning("No lastMeasurement or wrong format for sensor %r in box %s", s.get("_id"), box_id)
                continue
            ts = lm.get("createdAt")
            val = lm.get("value")
            if not ts or val is None:
                continue
            # parse timestamp
            try:
                entry_time = datetime.fromisoformat(ts.replace("Z", "+00:00")).replace(tzinfo=None)
            except ValueError:
                app.logger.warning("Invalid timestamp for box %s sensor %s: %r", box_id, s.get("_id"), ts)
                continue
            if entry_time < cutoff:
                # too old
                continue
            # parse value
            try:
                temps.append(float(val))
            except (TypeError, ValueError):
                app.logger.warning("Invalid temperature value for box %s sensor %s: %r", box_id, s.get("_id"), val)
                continue

    if not temps:
        return jsonify({"error": "No recent temperature data available"}), 503

    avg_temp = sum(temps) / len(temps)
    return jsonify({
        "average_temperature": round(avg_temp, 2),
        "unit": "°C",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200
    
if __name__ == "__main__":
    # Default to port 5000; in container we’ll expose this port
    app.run(host="0.0.0.0", port=PORT)
