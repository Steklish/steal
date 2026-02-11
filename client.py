import requests

# REPLACE THIS with the domain Railway generated for you
# Example: https://my-project.up.railway.app
SERVER_URL = "http://127.0.0.1:5000" 

# The specific endpoint we defined in the server code
ENDPOINT = f"{SERVER_URL}/send_message"

def send_message():
    msg = input("Enter message to send to server: ")
    
    payload = {"message": msg}
    
    try:
        print(f"Sending to {ENDPOINT}...")
        response = requests.post(ENDPOINT, json=payload)
        
        if response.status_code == 200:
            print("✅ Server Response:", response.json())
        else:
            print("❌ Error:", response.text)
            
    except Exception as e:
        print("❌ Connection Failed:", e)

if __name__ == "__main__":
    while True:
        send_message()
        print("-" * 20)