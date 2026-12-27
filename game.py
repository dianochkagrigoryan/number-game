"""Игра «Угадай число»."""
import random


def check_guess(secret, guess):
    """Сравнивает ответ игрока с загаданным числом."""
    if guess < secret:
        return "Моё число больше"
    if guess > secret:
        return "Моё число меньше"
    return "Угадали!"


def main():
    secret = random.randint(1, 100)
    attempts = 0
    print("Я загадал число от 1 до 100. Попробуйте угадать!")
    while True:
        text = input("Ваш вариант: ")
        if not text.isdecimal():
            print("Введите целое число")
            continue
        attempts += 1
        guess = int(text)
        print(check_guess(secret, guess))
        if guess == secret:
            print("Попыток:", attempts)
            break


if __name__ == "__main__":
    main()
