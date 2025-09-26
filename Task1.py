import datetime

def days_until_birthday(birthday):
    today = datetime.date.today()
    current_year_birthday = birthday.replace(year=today.year)
    if current_year_birthday < today:
        current_year_birthday = current_year_birthday.replace(year=today.year + 1)
    delta = current_year_birthday - today
    return delta.days
birthday = datetime.date(2025, 7 , 25)  # Example birthday
print(f"Days until birthday: {days_until_birthday(birthday)}")