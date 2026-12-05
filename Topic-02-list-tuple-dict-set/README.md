# Topic 2:List, Tuple, Dictionary and Set

## Overview

This topic focuses on Python's built-in data structures: Lists, Tuples, Dictionaries and Sets. It explores how these data structures can be used to solve practical problems involving queue management, route calculations, inventory consolidation, social network recommendations and fraud detection.

## Problems Covered

| S.No. | Problem                              | Main Data Structure       |
| ----- | ------------------------------------ | ------------------------- |
| 1     | Hospital OPD Queue Manager           | List                      |
| 2     | Delivery Route Waypoints with Tuples | Tuple                     |
| 3     | Multi-Warehouse Stock Consolidation  | Dictionary                |
| 4     | Social Network Follow Suggestions    | Set and Dictionary        |
| 5     | Card Fraud Velocity Detector         | Dictionary, Deque and Set |

---

## 1. Hospital OPD Queue Manager

### Description

Manages patient registration, emergency priority, cancellation and patient service in a hospital OPD queue.

### Logic Used

1. Maintain two lists: one for waiting patients and another for served patients.
2. Register patients at the end of the queue using `append()`.
3. Insert emergency patients at the beginning using `insert(0, ...)`.
4. Cancel a patient's registration using `remove()` after checking whether the patient exists.
5. Serve the next patient using `pop(0)` and add them to the served list.
6. Return the served patients and remaining waiting queue.

### Concepts Used

- Lists
- List methods: `append()`, `insert()`, `remove()` and `pop()`
- Loops and conditional statements
- `ast.literal_eval()`

---

## 2. Delivery Route Waypoints with Tuples

### Description

Processes delivery route coordinates and identifies the starting point, ending point and bounding box.

### Logic Used

1. Store route coordinates as a list of tuples.
2. Retrieve the first and last coordinates using indexing.
3. Separate latitude and longitude values into individual lists.
4. Calculate minimum and maximum latitude and longitude using `min()` and `max()`.
5. Combine the calculated values into a bounding box tuple.
6. Return the starting point, ending point and bounding box.

### Bounding Box Format

`(min_latitude, max_latitude, min_longitude, max_longitude)`

### Concepts Used

- Lists and Tuples
- Tuple indexing
- Tuple immutability
- Loops
- `min()` and `max()`

---

## 3. Multi-Warehouse Stock Consolidation

### Description

Combines inventory quantities from two warehouses and identifies products whose stock has reached or fallen below the reorder level.

### Logic Used

1. Create an empty dictionary to store consolidated stock.
2. Copy all SKU and quantity pairs from the first warehouse.
3. Iterate through the second warehouse dictionary.
4. Use `get()` to retrieve existing stock or return zero if the SKU is new.
5. Add the second warehouse quantity to the existing quantity.
6. Use list comprehension to identify products whose stock is less than or equal to the reorder level.
7. Sort the low-stock SKU list alphabetically.
8. Return the merged dictionary and low-stock list.

### Concepts Used

- Dictionaries
- Dictionary methods: `items()` and `get()`
- Dictionary updates
- List comprehension
- `sorted()`

---

## 4. Social Network Follow Suggestions

### Description

Suggests new accounts for a user to follow based on the accounts followed by their existing followees.

### Logic Used

1. Retrieve the accounts already followed by the user using `get()`.
2. Create an empty dictionary to maintain suggestion counts.
3. Iterate through each account followed by the user.
4. Retrieve the accounts followed by each of those accounts.
5. Exclude the user and accounts already followed.
6. Increase the suggestion count for each eligible account using `get()`.
7. Display the suggested accounts and their recommendation counts.

### Concepts Used

- Dictionaries
- Sets
- Nested loops
- Membership operators
- `get()` method
- Dictionary updates

---

## 5. Card Fraud Velocity Detector

### Description

Detects suspicious card transactions based on transaction frequency and the number of distinct devices used within specified time windows.

### Fraud Detection Rules

**Velocity Detection**

- Flags a card when it makes more than 3 transactions within 60 seconds.

**Device Hopping Detection**

- Flags a card when it uses 3 or more distinct devices within 10 minutes.

### Logic Used

1. Create dictionaries using `defaultdict(deque)` to maintain separate transaction windows for each card.
2. Create sets to track cards that have already triggered alerts.
3. Sort transactions based on timestamps.
4. Process each transaction and extract its transaction ID, card ID, device ID and timestamp.

**Velocity Detection** 5. Retrieve the transaction queue for the current card. 6. Remove expired timestamps older than 60 seconds. 7. Add the current timestamp to the queue. 8. If the queue contains more than 3 transactions, generate a `VELOCITY` alert if one has not already been generated for that card.

**Device Hopping Detection** 9. Retrieve the device transaction queue for the current card. 10. Remove entries older than 600 seconds. 11. Add the current timestamp and device ID. 12. Use a set comprehension to identify distinct devices. 13. If there are 3 or more distinct devices, generate a `DEVICE_HOPPING` alert if one has not already been generated for that card.

14. Return the generated fraud alerts.

### Concepts Used

- Dictionaries
- `defaultdict`
- `deque`
- Sets
- Sliding window technique
- Lambda functions
- Sorting
- Set comprehension

---

## Overall Concepts Practiced

- List creation, indexing and manipulation
- Tuple creation, unpacking and immutability
- Dictionary creation, iteration and updating
- Set operations and unique element identification
- Nested loops and conditional statements
- List and set comprehensions
- Built-in functions such as `min()`, `max()` and `sorted()`
- Dictionary methods such as `get()` and `items()`
- Queue operations using `deque`
- Sliding window technique
- Safe input parsing using `ast.literal_eval()`

## Learning Outcomes

By completing these problems, I gained practical experience in:

- Choosing appropriate data structures for different requirements.
- Managing queues and priority-based operations.
- Processing coordinate data using tuples.
- Consolidating and analyzing dictionary-based inventory.
- Generating recommendations using sets and dictionaries.
- Detecting suspicious transaction patterns using sliding windows.
- Applying Python data structures to real-world scenarios.

## Project Structure

Each problem is maintained in a separate folder with its own source code, tests, configuration files and README.

```text
python-core-oo-deepanwitha/
│
├── t02-p01-hospital-opd-queue-manager/
├── t02-p02-delivery-route-waypoints-with-tuples/
├── t02-p03-multi-warehouse-stock-consolidation/
├── t02-p04-social-network-follow-suggestions/
├── t02-p05-card-fraud-velocity-detector/
│
└── README.md
```

## Conclusion

This topic provided hands-on practice with Python's core data structures. By solving five practical problems, I learned how to select and combine Lists, Tuples, Dictionaries and Sets to implement efficient solutions for different real-world scenarios.
