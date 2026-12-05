from functools import wraps
import pytest

from resilient_exchange_rate_client.exchange_rate import (
    retry,
    ttl_cache
)


def test_retry_succeeds_on_third_attempt():

    calls = 0
    fake_time = [0.0]

    def fake_sleep(duration):
        fake_time[0] += duration

    @retry(times=3, sleep_fn=fake_sleep)
    def api_call():

        nonlocal calls
        calls += 1

        if calls <= 2:
            raise ConnectionError("Temporary failure")

        return 83.2

    assert api_call() == 83.2
    assert calls == 3


def test_cache_returns_saved_result(capsys):

    calls = 0
    fake_time = [100.0]

    def fake_clock():
        return fake_time[0]

    @ttl_cache(seconds=60, clock_fn=fake_clock)
    def get_rate(currency):

        nonlocal calls
        calls += 1

        return 83.2

    assert get_rate("USD") == 83.2

    fake_time[0] += 10

    assert get_rate("USD") == 83.2
    assert calls == 1

    captured = capsys.readouterr()
    assert "cache hit" in captured.out


def test_cache_expires_after_ttl():

    calls = 0
    fake_time = [100.0]

    def fake_clock():
        return fake_time[0]

    @ttl_cache(seconds=60, clock_fn=fake_clock)
    def get_rate(currency):

        nonlocal calls
        calls += 1

        return 83.2

    get_rate("USD")

    fake_time[0] += 60

    get_rate("USD")

    assert calls == 2


def test_retry_raises_after_all_attempts():

    calls = 0

    @retry(times=3, sleep_fn=lambda duration: None)
    def failing_api():

        nonlocal calls
        calls += 1

        raise ConnectionError("API unavailable")

    with pytest.raises(ConnectionError):
        failing_api()

    assert calls == 3


def test_decorator_preserves_function_name():

    @retry(times=3, sleep_fn=lambda duration: None)
    def sample_function():
        return "success"

    assert sample_function.__name__ == "sample_function"


def test_cache_supports_keyword_arguments():

    calls = 0
    fake_time = [100.0]

    def fake_clock():
        return fake_time[0]

    @ttl_cache(seconds=60, clock_fn=fake_clock)
    def get_rate(currency="USD"):

        nonlocal calls
        calls += 1

        return 83.2

    assert get_rate(currency="USD") == 83.2
    assert get_rate(currency="USD") == 83.2

    assert calls == 1
