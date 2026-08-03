from shell.lexer import tokenize


def test_simple_split():
    assert tokenize("echo hello world") == [
        "echo",
        "hello",
        "world",
    ]


def test_single_quotes():
    assert tokenize("echo 'hello world'") == [
        "echo",
        "hello world",
    ]


def test_preserve_spaces():
    assert tokenize("echo 'hello    world'") == [
        "echo",
        "hello    world",
    ]


def test_adjacent_quotes():
    assert tokenize("echo 'hello''world'") == [
        "echo",
        "helloworld",
    ]


def test_empty_quotes():
    assert tokenize("echo hello''world") == [
        "echo",
        "helloworld",
    ]


def test_cat_filename():
    assert tokenize("cat '/tmp/file name' '/tmp/file name with spaces'") == [
        "cat",
        "/tmp/file name",
        "/tmp/file name with spaces",
    ]