import httpx
import time

def main():
    print("Connecting to SSE server...")
    try:
        with httpx.stream("GET", "http://127.0.0.1:5000/stream") as response:
            print("Connected. Waiting for events...")
            for line in response.iter_lines():
                if line.startswith("data:"):
                    message = line[len("data:"):].strip()
                    print(f"Received: {message}")
    except httpx.ConnectError as e:
        print(f"Connection failed: {e}")
        print("Please ensure the server is running.")

if __name__ == "__main__":
    main()
