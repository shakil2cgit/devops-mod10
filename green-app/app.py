from flask import Flask, jsonify, render_template
import os

# Get the absolute path of the directory containing this file
base_dir = os.path.abspath(os.path.dirname(__file__))

# Initialize Flask with the explicit template folder path
app = Flask(__name__, template_folder=os.path.join(base_dir, 'templates'))

@app.route('/')
def home():
    # Get version from environment variable, default to "GREEN-v2" if not set
    version = os.environ.get('APP_VERSION', 'GREEN-v2')
    return render_template('index.html', version=version)

@app.route('/health')
def health():
    return jsonify({"status": "ok", "version": os.environ.get('APP_VERSION', 'GREEN-v2')})

if __name__ == '__main__':
    # Get port from environment variable, default to 5000 if not set
    port = int(os.environ.get('APP_PORT', 5000))
    # Runs the app on a local development server
    app.run(host='0.0.0.0', port=port, debug=False)
