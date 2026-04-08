def greet(name=None):
    if not name:
        return "Hello, Guest!"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("World"))