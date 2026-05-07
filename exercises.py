# def check_letter():
#     vowels = 'aeiou'
#     consonants = 'bcdfghjklmnpqrstvwxyz'

#     letter = input('Enter a letter: ').lower()
#     if letter in vowels:
#         print(f'The letter {letter} is a vowel')
#     elif letter in consonants:
#         print(f'The letter {letter} is a consonant')
#     else:
#         print(f'The letter {letter} is not a vowel or a consonant')

# check_letter()


# def check_voting_eligibility():
#     voting_age = 18

#     age = int(input('Enter your age:  '))
#     if age < 0:
#         print('Invalid age. Age cannot be negative.')
#     elif age < voting_age:
#         print('Not eligible to vote')
#     else:
#         print(f'User is {age} and is able to vote')

# check_voting_eligibility()

# def calculate_dog_years():
#     age = int(input("Input a dog's age: "))

#     if age <= 2:
#         dog_years = age * 10
#     else:
#         dog_years = (2 * 10) + (age - 2) * 7

#     print(f"The dog's age in dog years is {dog_years}.")

# calculate_dog_years()

def weather_advice():
    cold = input('Is it cold? (yes/no): ').lower() == 'yes'
    raining = input('Is it raining? (yes/no): ').lower() == 'yes'

    if cold and raining:
        print('Wear a waterproof coat')
    elif cold and not raining:
        print('Wear a warm coat')
    elif raining and not cold:
        print('Carry an umbrella')
    else:
        print('Enjoy the weather!')

weather_advice()

def determine_season():
    valid_months = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')

    month = input('Enter the month of the year (Jan - Dec): ').capitalize()
    day_input = input('Enter the day of the month: ')

    if month not in valid_months:
        print(f'Invalid month: {month}. Please enter a value from Jan to Dec.')
        return

    if not day_input.isdigit():
        print(f'Invalid day: {day_input}. Please enter a whole number.')
        return

    day = int(day_input)
    if day < 1 or day > 31:
        print(f'Invalid day: {day}. Day must be between 1 and 31.')
        return

    if month in ('Jan', 'Feb'):
        season = 'Winter'
    elif month == 'Mar':
        season = 'Winter' if day < 20 else 'Spring'
    elif month in ('Apr', 'May'):
        season = 'Spring'
    elif month == 'Jun':
        season = 'Spring' if day < 21 else 'Summer'
    elif month in ('Jul', 'Aug'):
        season = 'Summer'
    elif month == 'Sep':
        season = 'Summer' if day < 22 else 'Fall'
    elif month in ('Oct', 'Nov'):
        season = 'Fall'
    else:
        season = 'Fall' if day < 21 else 'Winter'

    print(f'{month} {day} is in {season}.')

determine_season()