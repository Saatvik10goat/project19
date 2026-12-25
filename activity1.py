valid = False

while not valid:
    try:
        bill = float(input("Enter the shopping bill: "))
        discount_percent = float(input("Enter the discount percent: "))
        people = int(input("Enter the number of people: "))

        discount_amount = bill * (discount_percent / 100)
        final_bill = bill - discount_amount
        per_person = final_bill / people

    except ValueError:
        print("Invalid input. Please type numbers only.")

    except ZeroDivisionError:
        print("Number of people cannot be 0.")

    else:
        print(f"Final bill: {final_bill:.2f}")
        print(f"Each person pays: {per_person:.2f}")
        valid = True

    finally:
        print("Attempt finished.")
