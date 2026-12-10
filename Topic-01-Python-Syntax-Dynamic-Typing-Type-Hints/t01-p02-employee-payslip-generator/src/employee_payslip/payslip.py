name=input("Enter name:")
sal=float(input("Enter salary: "))
hra_pct=float(input("Enter percentage: "))
pf_pct=float(input("Enter pf percentage: "))

def sal_calculation(name,sal,hra_pct,pf_pct):
    hr=(sal*40)/100
    pf=(sal*12)/100

    print(f"Name: {name}")
    print(f"Gross: {sal+hr}")
    print(f"pf : {pf}")
    print(f"Net salary: {sal+hr-pf}")

sal_calculation(name,sal,hra_pct,pf_pct)
