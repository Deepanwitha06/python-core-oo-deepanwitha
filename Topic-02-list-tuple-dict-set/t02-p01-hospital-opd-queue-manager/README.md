# Hospital OPD Queue Manager

## Description

A Python program that manages patient registration and service in a hospital OPD queue. It supports normal registrations, emergency patients, cancellations and serving the next patient.

## Operations

- **register:** Adds a patient to the end of the queue.
- **emergency:** Adds an emergency patient at the beginning of the queue.
- **cancel:** Removes a patient from the waiting queue.
- **next:** Serves the next patient and moves them to the served list.

## Logic Used

1. Create two empty lists: `queue` for waiting patients and `served` for patients who have been served.
2. Iterate through the given operations.
3. Extract the action from each operation.
4. Use conditional statements to identify the action:
   - For `register`, append the patient to the queue.
   - For `emergency`, insert the patient at index 0.
   - For `cancel`, check whether the patient exists before removing them.
   - For `next`, remove the first patient and add them to the served list if the queue is not empty.
5. Return both the served patients and remaining waiting queue.

## Concepts Used

- Lists
- Loops and conditional statements
- `append()`, `insert()`, `remove()` and `pop()`
- `ast.literal_eval()` for safe input parsing

## Output

Displays the list of served patients and the remaining waiting queue.

## Learning Outcome

Understanding how lists can be used to implement queue operations and manage priority-based processing.
