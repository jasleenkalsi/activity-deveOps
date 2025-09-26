from flask import Flask, request, render_template
import socket

app = Flask(__name__)

def get_container_ip():
    try:
        hostname = socket.gethostname()
        return socket.gethostbyname(hostname)
    except Exception:
        return "Unknown"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name', 'Guest')
        ip_address = get_container_ip()
        greeting = f"Hello {name}, I am greeting you from a Python container with IP {ip_address}"
        return render_template('index.html', greeting=greeting)
    else:
        return render_template('index.html', greeting=None)

