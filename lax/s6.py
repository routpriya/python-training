from datetime import datetime

def calculate_age(dob_str):
    dob = datetime.strptime(dob_str, "%Y-%m-%d")
    today = datetime.today()

    age = today.year - dob.year
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1
    return age

dob_input = input("enter your date of birth (YYYY-MM-DD): ")
age = calculate_age(dob_input)
print(f"your age is: {age}")


