# T03-P03: Suspicious IP Extraction from Server Logs

## Problem Description

Identify unique IP addresses that generated server errors (HTTP status 500 or above) and count the errors caused by each IP.

## Sample Input

```python
[
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503"
]
```

## Sample Output

```python
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

## Logic

1. Split each log line into individual fields.
2. Extract the IP address and HTTP status code.
3. Filter records with status codes of 500 or above.
4. Use set comprehension to identify unique IP addresses.
5. Use dictionary comprehension to count errors for each IP.
6. Sort IP addresses for predictable display.

## Concepts Practiced

- Set comprehension
- Dictionary comprehension
- String split()
- Conditional filtering
- sum() function
- Sorting

## Learning Outcome

Learned basic server log analysis by identifying suspicious IP addresses and counting their server errors using comprehensions.
