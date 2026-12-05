""" Program: Multi-Channel Alert Dispatcher

Description:
Dispatches alerts to multiple recipients through
different communication channels.

Concepts: Functions, *args, **kwargs,
          keyword-only parameters, dictionaries,
          dictionary unpacking, and list comprehension.
"""


def notify(channel, message, *recipients,
           priority='normal', **metadata) -> list[dict]:

    # Create one dispatch record for each recipient.
    dispatch_records = [
        {
            'channel': channel,
            'to': recipient,
            'msg': message,
            'priority': priority,
            **metadata
        }
        for recipient in recipients
    ]

    # Return all dispatch records.
    return dispatch_records


# Dispatch an alert to multiple recipients.
result = notify(
    'sms',
    'Server down',
    'ops1',
    'ops2',
    priority='high',
    region='south'
)

print(result)