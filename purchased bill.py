def read():
    cust_no = input("Enter Customer Number: ")
    cust_name = input("Enter Customer Name: ")
    cust_type = input("Enter Customer Type (P/UP): ").strip().upper()
    ino = input("Enter Item Number: ")
    itname = input("Enter Item Name: ")
    qty = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))
    return cust_no, cust_name, cust_type, ino, itname, qty, price
def billprice(qty, price):
    return qty * price
def discount(bill_amt, cust_type):
    if cust_type == "P":
        return bill_amt * 0.10
    else:
        return 0.0
def total_bill(bill_amt, disc_amt):
    return bill_amt - disc_amtcust_no, cust_name, cust_type, ino, itname, qty, price = read()
bill_amt = billprice(qty, price)
disc_amt = discount(bill_amt, cust_type)
net_bill = total_bill(bill_amt, disc_amt)

print("\n" + "=" * 45)
print("              PURCHASE BILL")
print("=" * 45)
print(f"{'Customer Number':<20}: {cust_no}")
print(f"{'Customer Name':<20}: {cust_name}")
print(f"{'Customer Type':<20}: {cust_type}")
print("-" * 45)
print(f"{'Item Number':<20}: {ino}")
print(f"{'Item Name':<20}: {itname}")
print(f"{'Quantity':<20}: {qty}")
print(f"{'Price':<20}: {price:.2f}")
print("-" * 45)
print(f"{'Bill Price':<20}: {bill_amt:.2f}")
print(f"{'Discount':<20}: {disc_amt:.2f}")
print(f"{'Total Bill':<20}: {net_bill:.2f}")
print("=" * 45)
