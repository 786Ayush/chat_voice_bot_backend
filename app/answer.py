from flask import Flask
from flask_cors import CORS   # ✅ Import Flask-CORS
from twilio.twiml.voice_response import VoiceResponse

app = Flask(__name__)

# ✅ Enable CORS for all routes
CORS(app)

@app.route("/", methods=['GET', 'POST'])
def hello_monkey():
    """Respond to incoming calls with a simple text message."""
    resp = VoiceResponse()
    resp.say("Hello from your pals at Twilio! Have fun.")
    return str(resp)

if __name__ == "__main__":
    # ✅ Debug mode for local testing
    app.run(debug=True)
