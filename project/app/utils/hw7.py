from functools import wraps


def add_prefix(prefix):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            return f"{prefix} {result}"
        return wrapper
    return decorator


@add_prefix("[INFO]")
def get_message():
    return "Application started"


print(get_message())