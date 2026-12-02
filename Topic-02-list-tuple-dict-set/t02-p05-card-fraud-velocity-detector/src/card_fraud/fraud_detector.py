"""Program: Card Fraud Velocity Detector

Description:
Detects suspicious card transactions using two rules:
1. More than 3 transactions within 60 seconds.
2. 3 or more distinct devices within 10 minutes.

Concepts: Dictionary, defaultdict, deque, sets and sliding windows."""

from collections import defaultdict, deque

transactions = [
    ('T1', 'C1', 'D1', 0),
    ('T2', 'C1', 'D1', 10),
    ('T3', 'C1', 'D1', 20),
    ('T4', 'C1', 'D1', 30),
    ('T5', 'C2', 'D1', 35),
    ('T6', 'C2', 'D2', 100),
    ('T7', 'C2', 'D3', 200)
]


def detect_fraud(transactions):
    velocity_windows = defaultdict(deque)
    device_windows = defaultdict(deque)

    velocity_alerted = set()
    device_alerted = set()

    alerts = []

    # Process transactions in timestamp order.
    transactions = sorted(transactions, key=lambda txn: txn[3])

    for txn_id, card, device, timestamp in transactions:

        # Rule 1: More than 3 transactions within 60 seconds.
        velocity_queue = velocity_windows[card]

        while velocity_queue and timestamp - velocity_queue[0] > 60:
            velocity_queue.popleft()

        velocity_queue.append(timestamp)

        if len(velocity_queue) > 3 and card not in velocity_alerted:
            alerts.append((txn_id, 'VELOCITY'))
            velocity_alerted.add(card)

        # Rule 2: 3 or more distinct devices within 10 minutes.
        device_queue = device_windows[card]

        while device_queue and timestamp - device_queue[0][0] > 600:
            device_queue.popleft()

        device_queue.append((timestamp, device))

        # Extract unique device IDs using a set.
        devices = {device for time, device in device_queue}

        if len(devices) >= 3 and card not in device_alerted:
            alerts.append((txn_id, 'DEVICE_HOPPING'))
            device_alerted.add(card)

    return alerts


result = detect_fraud(transactions)

print(result)
