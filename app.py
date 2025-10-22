import psutil
import platform
import socket
from flask import Flask, jsonify
from flask_cors import CORS

# Initialize the Flask app
app = Flask(__name__)
# Apply CORS (Cross-Origin Resource Sharing) to allow frontend requests
CORS(app)

@app.route('/api/stats')
def get_system_stats():
    """
    This is the API endpoint. It will be called by our frontend.
    It gathers system stats and returns them as a JSON object.
    """
    try:
        # Get CPU usage
        # interval=0.5 means we get the usage over the last 0.5 seconds
        cpu_usage = psutil.cpu_percent(interval=0.5)
        
        # Get Memory info
        memory = psutil.virtual_memory()
        mem_percent = memory.percent
        mem_total = round(memory.total / (1024**3), 2) # Convert to GB
        mem_used = round(memory.used / (1024**3), 2) # Convert to GB

        # Get Disk info (for the root '/')
        disk = psutil.disk_usage('/')
        disk_percent = disk.percent
        disk_total = round(disk.total / (1024**3), 2) # Convert to GB
        disk_used = round(disk.used / (1024**3), 2) # Convert to GB
        
        # Get Network/System info
        hostname = socket.gethostname()
        # Get local IP
        local_ip = socket.gethostbyname(hostname)
        os_info = f"{platform.system()} {platform.release()}"

        # Package it all up into a dictionary
        stats = {
            'cpu_usage': cpu_usage,
            'memory': {
                'percent': mem_percent,
                'total_gb': mem_total,
                'used_gb': mem_used
            },
            'disk': {
                'percent': disk_percent,
                'total_gb': disk_total,
                'used_gb': disk_used
            },
            'system': {
                'hostname': hostname,
                'local_ip': local_ip,
                'os': os_info
            }
        }
        
        # Return the dictionary as a JSON response
        return jsonify(stats)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# This part runs the app
if __name__ == '__main__':
    # host='0.0.0.0' makes it accessible on your local network
    app.run(debug=True, host='0.0.0.0', port=5000)