from dataclasses import dataclass
from functools import wraps
from hashlib import sha512
from os import getenv
from typing import Callable

from flask import request, g

from .exceptions import TransferixException
from .api_tokens import hash_token, load_api_tokens
from .main import app

AUTH_METHOD = getenv('TRANSFERIX_AUTH_METHOD', None)

if AUTH_METHOD == 'oidc':
    from flask_oidc import OpenIDConnect

    app.config['OIDC_CLIENT_SECRETS'] = getenv('TRANSFERIX_OIDC_CLIENT_SECRETS')
    oidc = OpenIDConnect(app)


@dataclass
class LoginInfo:
    logged_in: bool = False
    user: str = ''

    def login(self):
        # No special login method defined => login cannot be performed
        raise TransferixException('unauthenticated', 401)


class HeaderLoginInfo(LoginInfo):
    def __init__(self):
        if request.headers.get('Remote-User'):
            super().__init__(logged_in=True, user=request.headers['Remote-User'])
        else:
            super().__init__()


class TokenLoginInfo(LoginInfo):
    def __init__(self):
        header = request.headers.get('Authorization', '')
        token_hash = hash_token(header.removeprefix('Bearer ').strip())
        api_tokens = load_api_tokens()
        if token_hash in api_tokens.keys():
            super().__init__(logged_in=True, user=api_tokens[token_hash])
        else:
            super().__init__()


class OIDCLoginInfo(LoginInfo):
    def __init__(self):
        if oidc.user_loggedin:
            super().__init__(logged_in=True, user=g.oidc_user.profile.get('email', ''))
        else:
            super().__init__()

    def login(self):
        return oidc.redirect_to_auth_server()


def get_login_info() -> LoginInfo:
    apicall = request.is_json or request.path.startswith('/api/')
    match AUTH_METHOD:
        case 'oidc':
            return TokenLoginInfo() if apicall else OIDCLoginInfo()
        case 'remote_user' | 'remote-user':
            return TokenLoginInfo() if apicall else HeaderLoginInfo()
        case 'token':
            return TokenLoginInfo()
        case None:
            return LoginInfo(logged_in=True, user='anonymous')
        case _:
            raise Exception('Unknown authentication method')


def auth_required(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        login_info = get_login_info()
        if not login_info.logged_in:
            return login_info.login()

        return func(*args, **kwargs)

    return wrapper
