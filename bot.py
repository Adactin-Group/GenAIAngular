from flask import Flask, request, redirect, url_for
import subprocess
import time

app = Flask(__name__)

@app.route('/authenticate', methods=['POST'])
def authenticate():
    # Receive authentication status from AngularJS application
    auth_data = request.json
    if auth_data.get('authenticated'):
        # Start the Streamlit server
        start_streamlit_server()
        # Wait for the Streamlit server to start (adjust sleep time as needed)
        time.sleep(10)
        # Redirect to the Streamlit page
        return redirect(url_for('streamlit_page'))
    else:
        return 'Authentication failed', 401

def start_streamlit_server():
    # Command to run the Streamlit server
    streamlit_command = ['streamlit', 'run', 'streamlit_app.py']
    # Start the Streamlit server process
    subprocess.Popen(streamlit_command)

@app.route('/streamlit_page')
def streamlit_page():
    # Return a response with a message or render a template for the Streamlit page
    return 'Welcome to Streamlit page!'

if __name__ == "__main__":
    app.run(debug=True)
