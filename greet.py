import sys


def greet(name):
    """Return a friendly greeting for the given name."""
    if not name:
        return "Hello, stranger!"
    return f"Hello, {name}!"


def shout(name):
    """Return an enthusiastic greeting for the given name."""
    return greet(name).upper()


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    print(greet(name))
