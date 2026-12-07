import pytest
from app import create_app

@pytest.fixture
def client():
    return create_app().test_client()


def test_v1_list(client):
    r = client.get('/api/v1/items')
    assert r.status_code == 200
    assert r.json == [{'id': 1, 'name': 'Notebook'}, {'id': 2, 'name': 'Pen'}]


def test_v2_list(client):
    r = client.get('/api/v2/items')
    assert r.status_code == 200
    assert r.json['version'] == 'v2'
    assert r.json['count'] == 2
    assert r.json['items'][0]['price'] == 50

@pytest.mark.parametrize('version', ['v1', 'v2'])
def test_detail(client, version):
    r = client.get(f'/api/{version}/items/1')
    assert r.status_code == 200
    item = r.json if version == 'v1' else r.json['item']
    assert item['name'] == 'Notebook'
    assert ('price' in item) == (version == 'v2')

@pytest.mark.parametrize('version', ['v1', 'v2'])
def test_missing(client, version):
    r = client.get(f'/api/{version}/items/99')
    assert r.status_code == 404
    assert r.json == {'error': {'code': 404, 'message': 'Item not found'}}

@pytest.mark.parametrize('version', ['v1', 'v2'])
def test_method(client, version):
    r = client.post(f'/api/{version}/items')
    assert r.status_code == 405
    assert r.json['error']['code'] == 405
    assert 'GET' in r.headers['Allow']


def test_unknown_version(client):
    r = client.get('/api/v3/items')
    assert r.status_code == 404
    assert r.is_json


def test_internal_error():
    app = create_app()
    @app.get('/broken')
    def broken():
        raise RuntimeError('private detail')
    r = app.test_client().get('/broken')
    assert r.status_code == 500
    assert r.json == {'error': {'code': 500, 'message': 'Internal server error'}}
