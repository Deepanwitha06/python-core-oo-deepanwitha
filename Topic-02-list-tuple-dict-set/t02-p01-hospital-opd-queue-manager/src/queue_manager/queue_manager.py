"""Program: Hospital OPD Queue Manager

Description:
Manages a hospital patient queue by registering patients,
handling emergencies, cancelling registrations and serving patients.

Concepts: List, loops, conditions, append(), insert(), remove() and pop()."""

import ast

operations = ast.literal_eval(input("Enter operations: "))

def queue_manager(operations):
    queue = []
    served = []

    for operation in operations:
        action = operation[0]
        # Register a patient at the end of the queue.
        if action == "register":
            queue.append(operation[1])

        # Give emergency patients the highest priority.
        elif action == "emergency":
            queue.insert(0, operation[1])

        # Remove a patient from the waiting queue.
        elif action == "cancel":
            if operation[1] in queue:
                queue.remove(operation[1])

        # Serve the next patient in the queue.
        elif action == "next":
            if queue:
                served_person = queue.pop(0)
                served.append(served_person)

        else:
            print("Invalid action")

    return served, queue

served, queue = queue_manager(operations)
print("served =", served)
print("waiting =", queue)
