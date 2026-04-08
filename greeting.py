def greet(name=None):
    if name is None:
        return "Hello, Guest!"

    cleaned = str(name).strip()
    if cleaned == "":
        return "Hello, Guest!"

    return f"Hello, {cleaned}!"


if __name__ == "__main__":
    print(greet("World"))