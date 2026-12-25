from functools import wraps


def custom_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result
    return wrapper


# TODO: Implement run_in_background if needed, or remove this comment if not required._background if needed, or remove this comment if not required.
