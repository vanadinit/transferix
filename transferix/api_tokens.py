import json
from datetime import datetime, timezone
from hashlib import sha512
from os import chmod, replace
from secrets import token_urlsafe
from time import time

from .config import API_TOKEN_FILE

DELIMITER = '§'


def hash_token(token: str) -> str:
    return sha512(token.encode()).hexdigest()


def _read_tokens() -> set:
    try:
        with open(API_TOKEN_FILE, 'r') as fp:
            return set(fp.readlines())
    except FileNotFoundError:
        return set()


def _write_tokens(tokens: set):
    tmp = API_TOKEN_FILE.with_suffix('.tmp')
    with open(tmp, 'w') as fp:
        fp.write('\n'.join(sorted(tokens)) + '\n')
    chmod(tmp, 0o600)
    replace(tmp, API_TOKEN_FILE)


def load_api_tokens() -> dict:
    update = False
    api_tokens = {}

    saved_tokens = _read_tokens()
    updated_tokens = set()
    for saved_token in saved_tokens:
        token, name, expiry = saved_token.split(DELIMITER)
        if int(expiry) and int(time()) > int(expiry):
            update = True
        else:
            api_tokens[token] = name
            updated_tokens.add(saved_token)

    if update:
        _write_tokens(updated_tokens)

    return api_tokens


def generate_api_token(name: str, valid_for: int = 0) -> str:
    if DELIMITER in name:
        raise Exception(f'"{DELIMITER}" is not allowed in token name')
    token = token_urlsafe(50)
    expiry = time() + valid_for if valid_for else 0
    with open(API_TOKEN_FILE, 'a') as fp:
        fp.write(f'{hash_token(token)}{DELIMITER}{name}{DELIMITER}{int(expiry)}\n')
    chmod(API_TOKEN_FILE, 0o600)
    return token


def delete_api_token(name: str):
    saved_tokens = _read_tokens()
    api_tokens = {token for token in saved_tokens if token.split(DELIMITER)[1] != name}
    _write_tokens(api_tokens)


def list_api_tokens(fmt: str | None = None):
    saved_tokens = _read_tokens()
    api_tokens = {}
    for token in saved_tokens:
        _, k, v = token.split(DELIMITER)
        api_tokens[k] = v.strip()

    match fmt:
        case 'json':
            print(json.dumps(api_tokens))
        case 'table':
            if not api_tokens:
                print('No tokens found')
                return
            name_len = max(len(n) for n in api_tokens.keys())
            print('-' + '─' * (name_len + 25) + '-')
            print(f'│ {"Token ID":<{name_len}} │ {"Expires":<20} │')
            print('│-' + '-' * name_len + '-│-' + '-' * 20 + '-│')
            for name, expiry in api_tokens.items():
                if int(expiry):
                    dt = datetime.fromtimestamp(int(expiry), tz=timezone.utc)
                    exp = dt.strftime('%Y-%m-%d %H:%M UTC')
                else:
                    exp = '-'
                print(f'│ {name:<{name_len}} │ {exp:<20} │')
            print('-' + '─' * (name_len + 25) + '-')
        case _:
            raise Exception(f'invalid format: {fmt}')
