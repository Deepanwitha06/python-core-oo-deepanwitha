# T04-P05: Resilient Exchange-Rate Client with Retry and Cache Decorators

## Problem

Build a resilient exchange-rate client that handles temporary API
failures and reduces unnecessary API calls.

Implement two decorators:

- `retry(times=3)` - Retries failed function calls.
- `ttl_cache(seconds=60)` - Caches successful results for 60 seconds.

Inject clock and sleep functions to make the behavior testable
without real waiting.

## Concepts Covered

- Decorators
- Parameterized decorators
- Closures
- Nested functions
- `functools.wraps`
- `*args` and `**kwargs`
- Retry mechanism
- TTL caching
- Dependency injection
- Function composition
- Unit testing with pytest

## Sample Input

```python
get_rate("USD")
get_rate("USD")
```

The underlying API fails twice and then returns `83.2`.

## Expected Output

```text
attempt 1 failed
attempt 2 failed
83.2
cache hit
83.2
underlying calls = 3
```

## Program Logic

1. The retry decorator receives the maximum number of attempts.
2. The retry wrapper executes the original function.
3. Failed calls are retried after the injected sleep function runs.
4. The TTL cache checks whether a valid result already exists.
5. A valid cached result is returned without another API call.
6. Expired results are removed and the function is executed again.
7. Successful results are stored with their expiration timestamps.
8. The underlying call counter records actual executions.

## Decorator Order

```python
@ttl_cache(seconds=60)
@retry(times=3)
def get_rate(currency):
    ...
```

The cache is the outer decorator so that cache hits bypass retries.

## Testing

Run:

```powershell
python -m pytest -v
```

Tests cover retry success, retry exhaustion, cache hits,
cache expiration, function metadata, and keyword arguments.

## Outcome

Implemented reusable retry and TTL cache decorators using
closures and `functools.wraps`.

The client handles temporary failures and reduces paid API
calls by reusing successful results within the cache duration.
