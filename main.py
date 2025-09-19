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
            if guess < secret_number:
                print('загадане число більше')
            elif guess > secret_number:
                print('загадане число менше')
            else:
                print('Вітаю!' , nickname, ',' 'Ви вгадали число! Кількість спроб:', attempts)
                break
        else:
            print('Помилка! Введіть ціле число!')
    restart = input('Бажаєте зіграти ще раз? (введіть так або ні)')
    print('Кінець гри!')