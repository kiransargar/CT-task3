from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

document_content = ""

@app.route("/")
def index():
    return "Backend is running"

@socketio.on("connect")
def handle_connect():
    print("User connected")
    emit("load-document", document_content)

@socketio.on("document-change")
def handle_document_change(data):
    global document_content
    document_content = data
    emit("update-document", document_content, broadcast=True)

@socketio.on("disconnect")
def handle_disconnect():
    print("User disconnected")

if __name__ == "__main__":
    socketio.run(app, debug=True)
