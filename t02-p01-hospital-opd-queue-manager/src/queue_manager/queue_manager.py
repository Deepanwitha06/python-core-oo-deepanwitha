import ast

operations=ast.literal_eval(input("Enter  operations: "))

def queue_manager(operations):
    queue=[]
    served=[]
    for operation in operations:
        action=operation[0]
  
        if action=="register":                           #if registered add the patient to the queue
            queue.append(operation[1])
        elif action=="emergency":                     #insert at first
            queue.insert(0,operation[1]) 
        elif action=="cancel":                        #remove frok queue
            if operation[1] in queue:
                queue.remove(operation[1])
        elif action=="next":                           #will be served
            served_person=queue.pop(0)
            served.append(served_person)
        else:
            print("proper action")

    return served,queue

served,queue=queue_manager(operations)

print("served=",served)
print("waiting=",queue)
