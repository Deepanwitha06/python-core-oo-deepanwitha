import ast

operations=ast.literal_eval(input("Enter  operations: "))

def queue_manager(operations):
    queue=[]
    served=[]
    for operation in operations:
        action=opearation[0]
        person=opearation[1]

        if action=="register":
            queue.append(person)
        elif action=="emergency":
            queue.insert(0,person)
        elif action=="cancel":
            if person in queue:
                queue.remove(person)
        elif action=="next":
            served_person=queue.pop(0)
            served.append(served_person)
        else:
            print("proper action")

    return served,queue

served,queue=queue_manager(operations)

print("served=",served)
print("waiting=",queue)
