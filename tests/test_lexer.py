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


def test_preserve_single_quote_spaces():
    assert tokenize("echo 'hello    world'") == [
        "echo",
        "hello    world",
    ]


def test_adjacent_single_quotes():
    assert tokenize("echo 'hello''world'") == [
        "echo",
        "helloworld",
    ]


def test_empty_single_quotes():
    assert tokenize("echo hello''world") == [
        "echo",
        "helloworld",
    ]


def test_double_quotes():
    assert tokenize('echo "hello world"') == [
        "echo",
        "hello world",
    ]


def test_preserve_double_quote_spaces():
    assert tokenize('echo "hello    world"') == [
        "echo",
        "hello    world",
    ]


def test_adjacent_double_quotes():
    assert tokenize('echo "hello""world"') == [
        "echo",
        "helloworld",
    ]


def test_mixed_quotes_unquoted():
    assert tokenize('echo "hello"world') == [
        "echo",
        "helloworld",
    ]


def test_single_quote_inside_double_quotes():
    assert tokenize('echo "shell\'s test"') == [
        "echo",
        "shell's test",
    ]


def test_cat_double_quotes():
    assert tokenize('cat "/tmp/file name" "/tmp/\'file name\' with spaces"') == [
        "cat",
        "/tmp/file name",
        "/tmp/'file name' with spaces",
    ]

def test_escape_space():
    assert tokenize(r"echo three\ \ \ spaces") == [
        "echo",
        "three   spaces",
    ]


def test_escape_quotes():
    assert tokenize(r"echo \'hello\'") == [
        "echo",
        "'hello'",
    ]


def test_escape_backslash():
    assert tokenize(r"echo hello\\world") == [
        "echo",
        r"hello\world",
    ]


def test_escape_letter():
    assert tokenize(r"echo test\nexample") == [
        "echo",
        "testnexample",
    ]