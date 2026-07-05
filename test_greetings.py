from greetings import greet


def test_greet_includes_name():
    assert "Ada" in greet("Ada")


def test_greet_format():
    assert greet("Ada") == "Hello, Ada! Welcome aboard."
