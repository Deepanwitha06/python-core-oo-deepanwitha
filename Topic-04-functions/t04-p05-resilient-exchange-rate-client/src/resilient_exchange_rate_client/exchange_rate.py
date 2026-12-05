"""
Project: Resilient Exchange-Rate Client

Problem:
Implement retry and TTL cache decorators
for a function that retrieves exchange rates.

Concepts:
- Decorators
- Closures
- functools.wraps
- Retry mechanism
- TTL caching
- Dependency injection
"""


from functools import wraps
from time import monotonic, sleep


def retry(times=3, sleep_fn=sleep, delay=1):
    """
    Retry a function when it raises an exception.

    times:
        Maximum number of attempts.

    sleep_fn:
        Injected sleep function.

    delay:
        Waiting time between retry attempts.
    """

    if times < 1:
        raise ValueError("Retry times must be at least 1")

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            for attempt in range(1, times + 1):

                try:
                    return function(*args, **kwargs)

                except Exception:

                    print(f"attempt {attempt} failed")

                    if attempt == times:
                        raise

                    sleep_fn(delay)

        return wrapper

    return decorator


def ttl_cache(seconds=60, clock_fn=monotonic):
    """
    Cache successful function results for a specified duration.

    seconds:
        Cache validity duration.

    clock_fn:
        Injected clock function.
    """

    if seconds <= 0:
        raise ValueError("Cache duration must be positive")

    def decorator(function):

        cache = {}

        @wraps(function)
        def wrapper(*args, **kwargs):

            cache_key = (args, tuple(sorted(kwargs.items())))
            current_time = clock_fn()

            if cache_key in cache:

                expiry_time, cached_result = cache[cache_key]

                if current_time < expiry_time:
                    print("cache hit")
                    return cached_result

                del cache[cache_key]

            result = function(*args, **kwargs)

            cache[cache_key] = (
                clock_fn() + seconds,
                result
            )

            return result

        return wrapper

    return decorator


# --------------------------------------------------
# Injected clock and sleep functions for demonstration
# --------------------------------------------------

fake_time = [100.0]


def fake_clock():
    return fake_time[0]


def fake_sleep(duration):
    fake_time[0] += duration


# --------------------------------------------------
# Simulated exchange-rate API
# --------------------------------------------------

underlying_calls = 0


@ttl_cache(seconds=60, clock_fn=fake_clock)
@retry(times=3, sleep_fn=fake_sleep, delay=1)
def get_rate(currency):
    global underlying_calls

    underlying_calls += 1

    # Simulate two temporary API failures.
    if underlying_calls <= 2:
        raise ConnectionError("Temporary API failure")

    exchange_rates = {
        "USD": 83.2
    }

    return exchange_rates[currency]


# --------------------------------------------------
# Main execution
# --------------------------------------------------

if __name__ == "__main__":

    first_result = get_rate("USD")
    print(first_result)

    # Simulate 10 seconds passing.
    fake_time[0] += 10

    second_result = get_rate("USD")
    print(second_result)

    print("underlying calls =", underlying_calls)
