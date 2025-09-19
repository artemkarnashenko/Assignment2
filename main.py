import random
print('Вітаю в грі! Вкажіть Ваш нікнейм')
nickname=input('')
restart='так'
while restart=='так' or restart=='Так':
    secret_number = random.randint(1, 50)
    attempts = 0
    while True:
        user_input = input('введіть свій варіант: ')
        if user_input.isdigit():
            guess = int(user_input)
            attempts += 1