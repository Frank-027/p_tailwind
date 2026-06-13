from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

@app.route("/api/data")
def data():
    # Simuleer IoT data (ESP32 / MQTT later)
    return jsonify({
        "temperature": round(random.uniform(18, 30), 2),
        "humidity": round(random.uniform(40, 80), 2),
        "pressure": round(random.uniform(990, 1025), 2),
        "altitude": round(random.uniform(0, 1000), 2)
    })

@app.route("/")
def dashboard():

    cards = [
        {
            "title": "Temperature",
            "element_id": "temp",
            "value": "-- °C",
            "color": "text-red-500",
            "icon": "🌡️"
        },
        {
            "title": "Humidity",
            "element_id": "hum",
            "value": "-- %",
            "color": "text-blue-500",
            "icon": "💧"
        },
        {
            "title": "Pressure",
            "element_id": "press",
            "value": "-- hPa",
            "color": "text-green-500",
            "icon": "🔽"
        },
        {
            "title": "Altitude",
            "element_id": "alt",
            "value": "-- m",
            "color": "text-yellow-500",
            "icon": "🏔️"
        }
    ]

    return render_template("dashboard.html", cards=cards)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)