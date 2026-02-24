#Due Amount of change
total_bill = float(input("write the total amount of the bill: "))
total_pay = float(input("write the total amount that you have paid: "))
def due_amount(bill,paid):
     return paid - bill
dueamt = due_amount(total_bill,total_pay)
print("the amount that should be paid:", dueamt)