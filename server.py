#!/usr/bin/env python3
"""
Combined Server for FreeFire API and Web Interface
This script serves both the API endpoints and the web frontend.
"""

import os
import sys
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the existing app with all its routes
try:
    from app import app
except ImportError as e:
    print(f"Error importing app: {e}")
    sys.exit(1)

# Static file serving is already handled in app.py

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"[🚀] Starting FreeFire API Manager on port {port} ...")
    app.run(host='0.0.0.0', port=port, debug=False)