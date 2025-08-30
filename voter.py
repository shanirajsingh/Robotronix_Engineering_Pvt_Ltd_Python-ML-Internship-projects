from datetime import date
try:
    name = input('Enter you Name :').title().strip()
    if name.isalpha():
        birth_year = int(input("Enter birth year (YYYY): "))
        birth_month = int(input("Enter birth month (MM): "))
        today = date.today()
        current_year = today.year
        current_month = today.month
        
        age_years = current_year - birth_year
        age_months = current_month - birth_month

       

        if age_years > 18:
            print(f'{name} you can vote, your age is {age_years} {age_months}.')
        else:
            print(f'{name} you can not vote')
            years_remaining = 18 - age_years
            months_remaining = -age_months  

            
            print(f"You will turn 18 in {years_remaining} years and {months_remaining} months.")
                
    else:
        raise Exception('Name should contain only alphabates')
except Exception as e:
    print(f'Error ===> {e}')
else:
    print("Code of try block runs fine")
    print(f"Message : {name} yours detail saved sucessfully")
