try:
    age = int(input('Age: '))
    income = 20000
    risk = income/age
    print(age)
except ZeroDivisionError:
    print("Age can't be Zero")
except ValueError:
    print('Invalid Value')
    