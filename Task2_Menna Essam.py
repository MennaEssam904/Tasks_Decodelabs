total=0
while True:
    expense=input("Enter expense amount:")
    if expense.lower() =="done":
        break
    total=total+float(expense)
print("Total spent :",total)
