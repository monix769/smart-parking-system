"""WSGI entrypoint for production servers
Expose `app` for WSGI servers like Gunicorn or Waitress
"""
from app import app

# For WSGI servers, the callable is named `app`

if __name__ == '__main__':
    # Local development fallback
    app.run(host='0.0.0.0', port=5000, debug=False)
