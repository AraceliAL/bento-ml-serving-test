from edo.araceli_serving.main import hello_world

def test_hello_not_empty():
    ret = hello_world()
    assert len(ret) > 0
