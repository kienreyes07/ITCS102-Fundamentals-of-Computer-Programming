years = int(input("Enter years: "))
loan = float(input("Enter loan: "))

months = years * 12
prin= loan / months
bal = loan
print("Payment Schedule")
print("Months\t\t|Monthly Payment\t\t|Interest\t\t|Principal\t\t|Remaining Balance\t\t|")

for i in range(1, months +1):
    base_int= 0.03 * bal / 12
    mon_pay= prin + base_int
    bal = bal - prin
    if bal < 0.005:
        bal = 0
    print(f"{i}\t\t{round(mon_pay, 2)}\t\t\t\t{round(base_int, 2)}\t\t\t{round(prin, 2)}\t\t\t{round(bal, 2)}")

    #task 2

t=int(input("Enter size: "))


for x in range(t-1):
    for y in range(2*t-1):
        if y == t - 1 - x or y == t - 1 + x:
            print("*", end=" ")
        else:
            print(" ", end= " ")
    print()
print("* " * (2*t-1))

#task3
n=int(input("Enter size: "))

for x in range(n):
    for y in range(n):
        if x == 0 or x == n - y - 1 or x == n - 1:
            print("*",end= " ")
        else:
            print(" ",end= " ")
    print()
