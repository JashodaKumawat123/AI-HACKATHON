import time
from functools import wraps

def retry(times=3, delay=1):
    def deco(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            for i in range(times-1):
                try:
                    return f(*args, **kwargs)
                except Exception:
                    time.sleep(delay)
            return f(*args, **kwargs)
        return wrapped
    return deco
