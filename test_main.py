"""Small checks for main.process / main.is_balanced (stdlib only)."""

from main import is_balanced, process


def test_basic():
    assert is_balanced(b"()")
    assert is_balanced(b"([{}])")
    assert not is_balanced(b"([)]")
    assert not is_balanced(b"(")
    assert not is_balanced(b")")
    assert is_balanced(b"")
    assert is_balanced(b"a b ( c ) d")
    assert is_balanced(b'"<([)]>"\\') is False  # quotes/angle ignored, order wrong
    assert is_balanced(b'"<([{}])>"\\')


def test_ignored_bytes():
    assert is_balanced(b"\xef\xbb\xbf(\x00)")
    assert is_balanced(b"(\x0b\x0c)")
    assert is_balanced("(\u2028)".encode("utf-8"))
    assert is_balanced("（【｛｝】）".encode("utf-8"))  # lookalikes ignored


def test_lines():
    assert process(b"") == b""
    assert process(b"()\n") == b"true\n"
    assert process(b"()\n\n") == b"true\ntrue\n"  # empty last line
    assert process(b"\n") == b"true\n"
    assert process(b"([)]\n()\n(\n") == b"false\ntrue\nfalse\n"
    assert process(b"(\x0b)\n(\x0c)\n") == b"true\ntrue\n"  # VT/FF not breaks


def test_deep():
    depth = 10800
    assert is_balanced(b"(" * depth + b")" * depth)
    assert not is_balanced(b"(" * depth + b"]" + b")" * (depth - 1))


if __name__ == "__main__":
    test_basic()
    test_ignored_bytes()
    test_lines()
    test_deep()
    print("all tests passed")
