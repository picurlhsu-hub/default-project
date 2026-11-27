def greet(name: str) -> str:
    """回傳一句問候語。"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("World"))