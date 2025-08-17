import time
from flask import Flask, Response

app = Flask(__name__)

@app.route('/stream')
def stream():
    def event_stream():
        while True:
            # Send a time update every second
            yield f"data: The server time is {time.ctime()}\n\n"
            time.sleep(1)
    return Response(event_stream(), mimetype='text/event-stream')

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
