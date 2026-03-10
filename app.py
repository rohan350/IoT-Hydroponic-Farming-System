from flask import Flask, render_template, jsonify
import random
import time

app = Flask(__name__)

# Simulate sensor data
def get_sensor_data():
    return {
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(40, 80), 2),
        "ph": round(random.uniform(5.5, 7.5), 2)
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sensor-data')
def sensor_data():
    # simulate delay to mimic sensor reading
    time.sleep(1)
    data = get_sensor_data()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)



#http://127.0.0.1:5000/