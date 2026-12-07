#!/usr/bin/env python3
from os import environ

from flask import Flask, Response
from werkzeug.middleware.proxy_fix import ProxyFix

from .config import MAX_FILE_SIZE

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE
app.config["SECRET_KEY"] = environ['TRANSFERIX_SECRET_KEY']


@app.after_request
def _security_headers(response: Response):
    response.headers.setdefault('Referrer-Policy', 'no-referrer')
    response.headers.setdefault('X-Content-Type-Options', 'nosniff')
    response.headers.set('Cache-Control', 'no-store')
    return response


from . import web, errorhandler  # noqa

if environ.get('TRANSFERIX_ENABLE_API'):
    from . import api  # noqa

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
