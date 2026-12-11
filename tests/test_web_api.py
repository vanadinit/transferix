from urllib.parse import urlsplit


def test_unauthenticated_is_401(client_remote_unauth):
    r = client_remote_unauth.post('/new', data={'data': 'mysecret'})
    assert r.status_code == 401


def test_empty_textarea_is_400(client_remote_auth):
    r = client_remote_auth.post('/new', data={'data': ''})
    assert r.status_code == 400


def test_host_header_not_reflected(client_remote_auth):
    r = client_remote_auth.get('/request', headers={'Host': 'x"><script>alert(1)</script>'})
    assert '<script>alert(1)' not in r.get_data(as_text=True)


def test_share_and_reveal(client_simple):
    r = client_simple.post('/api/new', json={'data': 'geheim'})
    assert r.status_code == 201
    link = r.json['secret_link']
    path = urlsplit(link).path
    _, _, sid, key = path.split('/')
    assert client_simple.get(r.json['secret_link']).status_code == 200
    assert client_simple.post('/reveal', data={'sid': sid, 'key': key}).status_code == 200


def test_api_auth__share_and_reveal(client_remote_auth, bearer):
    r = client_remote_auth.post('/api/new', headers={'Authorization': f'Bearer {bearer}'}, json={'data': 'mysecret'})
    assert r.status_code == 201
    link = r.json['secret_link']
    path = urlsplit(link).path
    _, _, sid, key = path.split('/')

    r2 = client_remote_auth.post('/api/reveal', json={'sid': sid, 'key': key})
    assert r2.status_code == 200
    assert r2.json['secret'] == 'mysecret'
    assert r2.json['status'] == 'ok'

    r3 = client_remote_auth.post('/api/reveal', json={'sid': sid, 'key': key})
    assert r3.status_code == 410
    assert r3.json['status'] == 'error'
    assert r3.json['msg'] == 'already revealed'


def test_api_auth__request(client_remote_auth, bearer):
    r = client_remote_auth.post(
        '/api/request',
        headers={'Authorization': f'Bearer {bearer}', 'Content-Type': 'application/json'}
    )
    assert r.status_code == 201
    assert r.json['status'] == 'added'
    assert r.json['request_link']
    sid = r.json['sid']
    key = r.json['key']
    token = r.json['token']

    r2 = client_remote_auth.post('/api/request/ready', json={'sid': sid, 'token': token})
    assert r2.status_code == 200
    assert r2.json['status'] == 'waiting'

    r3 = client_remote_auth.post('/new', data={'data': 'requested secret', 'sid': sid, 'key': key})
    assert r3.status_code == 201

    r4 = client_remote_auth.post('/api/request/ready', json={'sid': sid, 'token': token})
    assert r4.status_code == 200
    assert r4.json['status'] == 'ready'

    r5 = client_remote_auth.post('/api/reveal', json={'sid': sid, 'key': key, 'token': token})
    assert r5.status_code == 200
    assert r5.json['status'] == 'ok'
    assert r5.json['secret'] == 'requested secret'

    r6 = client_remote_auth.post('/api/reveal', json={'sid': sid, 'key': key, 'token': token})
    assert r6.status_code == 410
    assert r6.json['status'] == 'error'
    assert r6.json['msg'] == 'already revealed'
