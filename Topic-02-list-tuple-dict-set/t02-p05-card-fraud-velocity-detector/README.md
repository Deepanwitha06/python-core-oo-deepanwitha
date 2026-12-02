# Card Fraud Velocity Detector

## Description

A Python program that detects suspicious card transactions using transaction frequency and device usage within specified time windows.

## Fraud Detection Rules

### 1. Velocity Detection

Flags a card when it makes more than 3 transactions within 60 seconds.

### 2. Device Hopping Detection

Flags a card when it uses 3 or more distinct devices within 10 minutes.

## Logic Used

1. Create dictionaries using `defaultdict(deque)` to maintain separate transaction windows for each card.
2. Create two sets to track cards that have already triggered velocity and device-hopping alerts.
3. Sort transactions based on their timestamps.
4. Process each transaction and extract its transaction ID, card ID, device ID and timestamp.

### Velocity Detection

5. Retrieve the transaction queue for the current card.
6. Remove timestamps older than 60 seconds using `popleft()`.
7. Add the current transaction timestamp to the queue.
8. If the queue contains more than 3 transactions and the card has not already triggered this alert, generate a `VELOCITY` alert.

### Device Hopping Detection

9. Retrieve the device transaction queue for the current card.
10. Remove entries older than 600 seconds (10 minutes).
11. Add the current timestamp and device ID to the queue.
12. Use a set comprehension to find the distinct devices in the current window.
13. If there are 3 or more distinct devices and the card has not already triggered this alert, generate a `DEVICE_HOPPING` alert.

14. Return the list of generated alerts.

## Concepts Used

- Dictionaries
- `defaultdict`
- `deque`
- Sets
- Sliding window technique
- Lambda functions
- Sorting
- List operations

## Output

Displays fraud alerts containing the transaction ID and the detected fraud type.

## Learning Outcome

Understanding how dictionaries, queues and sets can be combined to process transaction streams and detect suspicious activity.
