def greet(name: str) -> str:
    """回傳一句問候語。"""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """回傳兩個數字的總和。"""
    return a + b


if __name__ == "__main__":
    print(greet("World"))
    print(f"1 + 2 = {add(1, 2)}")