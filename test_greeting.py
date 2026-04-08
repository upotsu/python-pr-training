from greeting import greet


def test_greet_normal():
    assert greet("Taro") == "Hello, Taro!"


def test_greet_none():
    assert greet(None) == "Hello, Guest!"


def test_greet_empty():
    assert greet("") == "Hello, Guest!"


def test_greet_blank():
    assert greet("   ") == "Hello, Guest!"t!"