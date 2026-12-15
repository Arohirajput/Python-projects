employee = []

print("Welcome to Employee Management system")
 while True:
    print("\n1.Add Employee")
    print("2.view Employee")
    print("3.Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        name = input("enter employee name:")
        emp_id = input("Enter employee  ID:")
        salary = float(input("Enter salary:"))

        employee ={
            "Name": name"
            "ID": emp_id,
            "Salary": salary
        }
        employee.append(employee)
        print("Employee added succesfully!")

    elif choice == "2":
        if len(employee)== 0:
            print("No employee found!")
        else:
            for emp in employees:
                print("\nEmployee Details:")
                print("Name:", emp["Name"])
                print("Salary:",emp["Salary"])

    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")