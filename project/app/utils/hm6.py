from functools import wraps


def pack_result(func):
    @wraps(func)
    def wrapper(*args):
        res = func(*args)
        return {"result": res, "status": "success"}

    return wrapper

@pack_result
def add(a, b):
    return a + b

@pack_result
def multiply(a, b):
    return a * b

@pack_result
def greet(name):
    return f"Привіт, {name}!"

@pack_result
def is_even(number):
    return number % 2 == 0

print(add(2, 3))
print(multiply(4, 6))
print(greet("Оля"))
print(is_even(7))

def test_pack_result():
    assert add(2, 3) == {"result": 5, "status": "success"}
    assert greet("Оля") == {"result": "Привіт, Оля!", "status": "success"}
    assert is_even(7) == {"result": False, "status": "success"}

test_pack_result()