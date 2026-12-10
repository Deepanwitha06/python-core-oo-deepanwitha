units=int(input("Enter the units:"))

def calculate_bill(units):
    total=0
    temp=units
    if (units<=100) :
        pass
    elif (units>100 and units<=200):
        total+=(units-100)*2.5
    else:
        total+=(units-200)*4
        total+=(100*2.5)

    print(f"Units: {temp}")
    print(f"Energy charged: {total:.2f}")
    print("Fixed charge: 50.00")
    sum=total+50
    print(f"Total payable: {sum:.2f}")

calculate_bill(units)