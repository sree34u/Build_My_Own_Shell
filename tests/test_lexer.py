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

def test_backslash_in_single_quotes():
    assert tokenize(r"echo 'multiple\\slashes'") == [
        "echo",
        r"multiple\\slashes",
    ]

def test_quotes_literal_in_single_quotes():
    assert tokenize(r'echo \'every\"thing_is\"literal\'') == [
        "echo",
        '\'every"thing_is"literal\'',
    ]

def test_double_quote_escape_quote():
    assert tokenize(r'echo "inside\"quote"') == [
        "echo",
        'inside"quote',
    ]


def test_double_quote_escape_backslash():
    assert tokenize(r'echo "hello\\world"') == [
        "echo",
        r"hello\world",
    ]


def test_double_quote_preserve_backslash():
    assert tokenize(r'echo "test\nexample"') == [
        "echo",
        r"test\nexample",
    ]


def test_mixed_double_quote():
    assert tokenize(r'echo "inside\"literal_quote."outside\"') == [
        "echo",
        'inside"literal_quote.outside"',
    ]

def test_quoted_executable():
    assert tokenize("'my program' arg1") == [
        "my program",
        "arg1",
    ]


def test_double_quoted_executable():
    assert tokenize('"exe with spaces" file.txt') == [
        "exe with spaces",
        "file.txt",
    ]


def test_mixed_quotes_executable():
    assert tokenize('"exe with \'single quotes\'" file') == [
        "exe with 'single quotes'",
        "file",
    ]


def test_single_quotes_executable():
    assert tokenize('\'exe with "double quotes"\' file') == [
        'exe with "double quotes"',
        "file",
    ]