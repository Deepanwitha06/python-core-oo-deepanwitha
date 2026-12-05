# T04-P03: Multi-Channel Alert Dispatcher

## Problem Description

An operations team sends alerts to multiple on-call
engineers through different communication channels.

The program generates one dispatch record for each
recipient and includes additional metadata.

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

## Sample Output

```python
[
    {'channel': 'sms', 'to': 'ops1', 'msg': 'Server down',
     'priority': 'high', 'region': 'south'},
    {'channel': 'sms', 'to': 'ops2', 'msg': 'Server down',
     'priority': 'high', 'region': 'south'}
]
```

## Logic

1. Define the notify() function.
2. Accept channel and message as parameters.
3. Collect recipients using \*args.
4. Set normal as the default priority.
5. Collect additional metadata using \*\*kwargs.
6. Iterate through all recipients.
7. Create one dictionary for each recipient.
8. Unpack metadata into every dictionary.
9. Return the dispatch records as a list.

## Concepts Practiced

- Functions
- \*args
- \*\*kwargs
- Keyword-only parameters
- Default parameters
- Dictionaries
- Dictionary unpacking
- List comprehension
- Return values
- Type hints

## Learning Outcome

Learned how to use \*args and \*\*kwargs to build
flexible functions that accept multiple recipients
and additional metadata.
