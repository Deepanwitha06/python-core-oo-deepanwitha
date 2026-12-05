# Topic 4 – Functions

## Overview

This topic focuses on Python functions and how they are used to build reusable, modular, flexible, and maintainable applications.

Functions allow developers to divide complex programs into smaller reusable units. Python also supports advanced function features such as default parameters, keyword-only parameters, variadic arguments, first-class functions, closures, and decorators.

## Learning Objectives

- Understand function definitions and function calls.
- Work with default parameters.
- Understand positional and keyword arguments.
- Use keyword-only parameters.
- Work with variadic positional arguments (`*args`).
- Work with variadic keyword arguments (`**kwargs`).
- Understand return values and type hints.
- Understand first-class functions.
- Create and use closures.
- Implement nested functions.
- Understand higher-order functions.
- Implement decorators using closures.
- Use `functools.wraps`.
- Build function pipelines.
- Implement retry and caching mechanisms.

---

# Problem 1: Forex Currency Converter

**Difficulty:** Easy

**Folder:** `t04-p01-forex-currency-converter`

## Industry Scenario

A financial application needs to convert currencies using exchange rates. The conversion function should support default currencies, custom exchange rates, and an optional service fee.

## Problem Statement

Implement a function:

```python
def convert(amount, from_cur='USD', to_cur='INR',
            rates=None, *, fee_pct=0.0):
```

The function should:

1. Accept the amount to convert.
2. Use USD as the default source currency.
3. Use INR as the default target currency.
4. Accept custom exchange rates.
5. Apply an optional percentage fee.
6. Return the converted amount rounded to two decimal places.

**Note:** The sample output implies that the fee is deducted from the converted amount.

## Concepts Covered

- Function parameters
- Default arguments
- Keyword-only arguments
- Dictionaries
- Return values
- Arithmetic operations
- Optional arguments

## Sample Input

```python
convert(100)
convert(100, fee_pct=1.5)
```

## Expected Output

```text
8300.00
8175.50
```

## Program Logic

1. Initialize default exchange rates if no custom rates are supplied.
2. Retrieve the exchange rate using the source and target currencies.
3. Multiply the amount by the exchange rate.
4. Calculate the percentage fee.
5. Subtract the fee from the converted amount.
6. Round and return the final result.

## Key Learning

Default parameters provide convenient values, while keyword-only parameters make optional configuration explicit.

---

# Problem 2: Patient BMI Screening

**Difficulty:** Easy

**Folder:** `t04-p02-patient-bmi-screening`

## Industry Scenario

A healthcare application needs to calculate a patient's Body Mass Index (BMI) and classify the result into a health category.

## Problem Statement

Implement the function:

```python
def bmi_and_category(weight_kg, height_m) -> tuple[float, str]:
```

The function should:

1. Accept weight in kilograms.
2. Accept height in meters.
3. Calculate BMI.
4. Classify the BMI into a category.
5. Reject non-positive weight or height using `ValueError`.
6. Return the BMI rounded to two decimal places and its category.

## BMI Formula

```text
BMI = weight / (height × height)
```

## BMI Categories

| BMI Range        | Category    |
| ---------------- | ----------- |
| Below 18.5       | Underweight |
| 18.5 to below 25 | Normal      |
| 25 to below 30   | Overweight  |
| 30 and above     | Obese       |

## Concepts Covered

- Function parameters
- Return values
- Type hints
- Tuples
- Conditional statements
- Arithmetic operators
- Exception handling
- Input validation

## Sample Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## Expected Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## Program Logic

1. Validate that weight and height are positive.
2. Calculate BMI using the formula.
3. Check the BMI against the category ranges.
4. Assign the corresponding category.
5. Round the BMI to two decimal places.
6. Return the BMI and category as a tuple.

## Key Learning

Functions can return multiple related values using tuples. Input validation prevents invalid calculations.

---

# Problem 3: Multi-Channel Alert Dispatcher

**Difficulty:** Intermediate

**Folder:** `t04-p03-multi-channel-alert-dispatcher`

## Industry Scenario

A monitoring system needs to send alerts through multiple channels, such as SMS, email, or other notification services.

Different recipients may receive the same message with additional metadata such as region, ticket ID, and priority.

## Problem Statement

Implement the function:

```python
def notify(channel, message, *recipients,
           priority='normal', **metadata) -> list[dict]:
```

The function should:

1. Accept a notification channel.
2. Accept a message.
3. Accept any number of recipients using `*recipients`.
4. Use `normal` as the default priority.
5. Collect additional keyword arguments using `**metadata`.
6. Create one dispatch record for each recipient.
7. Return a list of dictionaries.

## Concepts Covered

- Positional arguments
- Default parameters
- Variadic positional arguments (`*args`)
- Keyword-only parameters
- Variadic keyword arguments (`**kwargs`)
- Dictionaries
- List comprehensions
- Dictionary unpacking
- Return values

## Sample Input

```python
notify(
    'sms',
    'Server down',
    'ops1',
    'ops2',
    priority='high',
    region='south'
)
```

## Expected Output

```python
[
    {
        'channel': 'sms',
        'to': 'ops1',
        'msg': 'Server down',
        'priority': 'high',
        'region': 'south'
    },
    {
        'channel': 'sms',
        'to': 'ops2',
        'msg': 'Server down',
        'priority': 'high',
        'region': 'south'
    }
]
```

## Program Logic

1. Receive the channel and message.
2. Collect all recipients into a tuple using `*recipients`.
3. Use the supplied priority or the default value.
4. Collect additional keyword arguments into a dictionary using `**metadata`.
5. Iterate through the recipients.
6. Create a dictionary for each recipient.
7. Unpack the metadata into every dispatch record.
8. Return the list of dispatch records.

## Key Learning

`*args` collects multiple positional arguments, while `**kwargs` collects additional keyword arguments. These features make functions flexible and reusable.

---

# Problem 4: Composable Discount Rules Engine

**Difficulty:** Intermediate

**Folder:** `t04-p04-composable-discount-rules-engine`

## Industry Scenario

Marketing teams frequently introduce or modify discount campaigns. Developers should not need to add a new conditional branch for every campaign.

A flexible discount engine can use reusable functions that represent individual discount rules.

## Problem Statement

Create three rule factories:

```python
percent_off(pct)
flat_off(amount)
min_price(floor)
```

Each factory should return a function.

Implement:

```python
def apply_discounts(price, rules):
```

The function should apply all rules in the supplied order.

### Discount Rules

| Rule               | Purpose                                         |
| ------------------ | ----------------------------------------------- |
| `percent_off(pct)` | Reduces the price by a percentage               |
| `flat_off(amount)` | Subtracts a fixed amount                        |
| `min_price(floor)` | Ensures the price does not fall below a minimum |

## Concepts Covered

- First-class functions
- Closures
- Nested functions
- Higher-order functions
- Function factories
- Function pipelines
- List of functions
- Return values

## Sample Input

```python
apply_discounts(
    2000.0,
    [percent_off(10), flat_off(100), min_price(500)]
)

apply_discounts(
    550.0,
    [percent_off(10), flat_off(100), min_price(500)]
)
```

## Expected Output

```text
1700.0
500.0
```

## Program Logic

1. Create `percent_off(pct)` to return a function that applies a percentage discount.
2. Create `flat_off(amount)` to return a function that subtracts a fixed amount.
3. Create `min_price(floor)` to return a function that enforces the minimum price.
4. Store the returned functions in a list.
5. Pass the original price and rule list to `apply_discounts()`.
6. Iterate through the rules.
7. Pass the updated price to each successive rule.
8. Return the final price.

## Key Learning

A closure remembers variables from its enclosing function. First-class functions allow functions to be stored in lists and passed to other functions.

Function pipelines allow multiple operations to be composed without hardcoding every possible combination.

---

# Problem 5: Resilient Exchange-Rate Client with Retry and Cache Decorators

**Difficulty:** Hard

**Folder:** `t04-p05-resilient-exchange-rate-client`

## Industry Scenario

A fintech application calls an exchange-rate API that may fail temporarily.

Repeated API requests can also increase costs. The application therefore needs:

- Retry logic for temporary failures.
- Caching to avoid unnecessary API requests.
- A configurable cache expiration time.
- Testable time and sleep behavior.
- Accurate counting of calls to the underlying API.

## Problem Statement

Implement two decorators:

```python
@retry(times=3)
@ttl_cache(seconds=60)
```

### Retry Decorator

The retry decorator should:

1. Accept the maximum number of attempts.
2. Execute the decorated function.
3. Catch transient exceptions.
4. Retry the function when it fails.
5. Return the result when successful.
6. Raise the final exception if all attempts fail.

### TTL Cache Decorator

The cache decorator should:

1. Accept the cache duration in seconds.
2. Store successful function results.
3. Return cached results while they remain valid.
4. Execute the underlying function when the cache expires.
5. Avoid caching failed calls.

### Additional Requirements

- Use closures.
- Use `functools.wraps`.
- Inject clock and sleep functions so behavior can be tested.
- Count real calls to the underlying function.

## Concepts Covered

- Decorators
- Closures
- Higher-order functions
- Nested functions
- `functools.wraps`
- Function wrapping
- Exception handling
- Retry mechanisms
- TTL caching
- Dependency injection
- Time-based expiration
- API call optimization

## Sample Scenario

The underlying `get_rate('USD')` function fails twice and succeeds on the third attempt, returning `83.2`.

The second call occurs 10 seconds later, within the 60-second cache duration.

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

1. Define a function that retrieves the exchange rate.
2. Wrap it with a TTL cache decorator.
3. Wrap the cached function with a retry decorator.
4. On the first request, the cache is empty.
5. The retry decorator executes the cached function.
6. The underlying API fails twice and succeeds on the third attempt.
7. The successful result is stored in the cache.
8. A second request within 60 seconds returns the cached value.
9. The underlying function is not called again.
10. The final underlying call count remains three.

## Key Learning

Decorators extend function behavior without changing the original function implementation.

Closures allow decorators to remember configuration values, while `functools.wraps` preserves the metadata of the original function.

Retry and caching are common production techniques for improving service reliability and reducing unnecessary API costs.

---

# Topic 4 – Overall Concepts Summary

| No. | Concept                 | Description                                    |
| --- | ----------------------- | ---------------------------------------------- |
| 1   | Function                | Reusable block of code                         |
| 2   | Default Parameters      | Parameters with predefined values              |
| 3   | Keyword Arguments       | Arguments passed using parameter names         |
| 4   | Keyword-only Parameters | Parameters that must be passed by name         |
| 5   | `*args`                 | Collects variable positional arguments         |
| 6   | `**kwargs`              | Collects variable keyword arguments            |
| 7   | Return Values           | Values returned from a function                |
| 8   | Type Hints              | Indicate expected parameter and return types   |
| 9   | First-Class Functions   | Functions treated as regular values            |
| 10  | Nested Functions        | Functions defined inside other functions       |
| 11  | Closures                | Functions that remember enclosing variables    |
| 12  | Higher-Order Functions  | Functions that accept or return functions      |
| 13  | Decorators              | Functions that extend other functions          |
| 14  | `functools.wraps`       | Preserves original function metadata           |
| 15  | Function Pipelines      | Sequential execution of functions              |
| 16  | Dependency Injection    | Supplying dependencies from outside a function |
| 17  | Retry                   | Re-executing operations after failures         |
| 18  | TTL Cache               | Storing results for a limited time             |

---

# Topic 4 – Industry Applications

| Concept                | Real-World Application                          |
| ---------------------- | ----------------------------------------------- |
| Default parameters     | Currency conversion configuration               |
| Return values          | BMI calculation and reporting                   |
| `*args` and `**kwargs` | Multi-recipient notification systems            |
| First-class functions  | Configurable business rules                     |
| Closures               | Discount rule factories                         |
| Function pipelines     | Sequential data processing                      |
| Decorators             | Logging, authentication, timing, and validation |
| Retry                  | Resilient API communication                     |
| TTL caching            | Reducing repeated API requests                  |
| Dependency injection   | Testing time-dependent and external behavior    |

---

# Final Learning Outcomes

After completing Topic 4, the following skills have been practiced:

- Creating reusable Python functions.
- Using positional, keyword, default, and keyword-only parameters.
- Handling variable numbers of arguments.
- Returning multiple values.
- Working with first-class functions.
- Creating closures and function factories.
- Passing functions as arguments.
- Building function pipelines.
- Implementing decorators.
- Preserving function metadata using `functools.wraps`.
- Implementing retry and TTL cache mechanisms.
- Writing modular and maintainable application code.

**Topic 4 completed: Functions**

All five problems cover the progression from basic function parameters and return values to advanced closures, decorators, retry logic, and caching.
