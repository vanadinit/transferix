#!/usr/bin/env python3

def __getattr__(name):
    if name == 'app':
        from .main import app
        return app
    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')


if __name__ == '__main__':
    from .main import app

    app.run(host='127.0.0.1', port=5000, debug=True)
