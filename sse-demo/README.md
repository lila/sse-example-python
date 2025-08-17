# SSE (Server-Sent Events) Demo

This project demonstrates a simple Server-Sent Events (SSE) setup using a Flask server and a Python command-line client.

## Project Structure

- `server/`: Contains the Flask server application.
- `client/`: Contains the Python command-line client.

## Setup

1. **Install dependencies for the server:**
   ```bash
   pip install -r server/requirements.txt
   ```

2. **Install dependencies for the client:**
   ```bash
   pip install -r client/requirements.txt
   ```

## Running the Demo

1. **Start the server:**
   Open a terminal and run the following command:
   ```bash
   python sse-demo/server/app.py
   ```
   The server will start on `http://0.0.0.0:5000`.

2. **Run the client:**
   Open a second terminal and run the following command:
   ```bash
   python sse-demo/client/client.py
   ```
   The client will connect to the server and start printing the events it receives. You should see a message with the current server time printed every second.

## Using with GitHub Codespaces

This project is configured to run in GitHub Codespaces. To use it, simply open this repository in a codespace. The environment will be automatically configured, and all dependencies will be installed.

Once the codespace is ready, you can follow the "Running the Demo" instructions above in the codespace terminals. The server port (5000) will be automatically forwarded.
