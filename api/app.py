from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)

@app.get("/hello")
def hello():
    msg = os.getenv("HELLO_MESSAGE", "Hola desde Docker 👋")
    return {"message": msg}

@app.get("/time")
def time():
    return {"time": datetime.now().isoformat()}

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
