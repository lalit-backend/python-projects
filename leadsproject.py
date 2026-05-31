leads = []
while True:
    # Customer 1
    name1 = input("Customer 1 Name : ")
    phone1 = int(input("Customer 1 Phone : "))
    customer1 = {
        "Name": name1,
        "Phone": phone1
    }
    # Customer 2
    name2 = input("Customer 2 Name : ")
    phone2 = int(input("Customer 2 Phone : "))
    customer2 = {
        "Name": name2,
        "Phone": phone2
    }
    leads.extend([customer1, customer2])
    choice = input("Add more? yes/no : ")
    if choice == "no":
        break
print("----All Leads Data----")
for lead in leads:
    print(lead)