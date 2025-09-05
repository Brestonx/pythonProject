import pytest
import requests




@pytest.mark.api
def test_get():
    params = {'name' : 'Elya'}
    r = requests.get('https://playground.learnqa.ru/api/hello', params=params)
    assert r.status_code == 200
    print(r.json())


