import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# This is the endpoint (address) the client will talk to
@app.route('/send_message', methods=['POST'])
def receive_message():
    # Check if the request contains JSON data
    data = request.get_json()
    
    if not data or 'message' not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data['message']
    
    # --- PRINT TO CONSOLE ---
    # This will show up in your Railway Deploy Logs
    print(f"📨 NEW MESSAGE RECEIVED: {user_message}", flush=True)
    # ------------------------

    return jsonify({"status": "success", "received": user_message}), 200

@app.route('/')
def home():
    return "Server is running! Send POST requests to /send_message"

if __name__ == '__main__':
    # Railway assigns a PORT via environment variables. 
    # We must listen on 0.0.0.0 to be accessible.
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)