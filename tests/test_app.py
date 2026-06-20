from app import create_app

def test_health_and_record_flow(tmp_path):
    app = create_app({'TESTING': True, 'DATABASE': str(tmp_path / 'test.db')})
    client = app.test_client()
    assert client.get('/health').get_json()['ok'] is True
    assert client.post('/api/records', json={'name': 'Örnek', 'value': 12.5}).status_code == 201
    assert client.get('/api/summary').get_json()['count'] == 1

def test_invalid_record_is_rejected(tmp_path):
    app = create_app({'TESTING': True, 'DATABASE': str(tmp_path / 'test.db')})
    assert app.test_client().post('/api/records', json={'name': '', 'value': 1}).status_code == 400
