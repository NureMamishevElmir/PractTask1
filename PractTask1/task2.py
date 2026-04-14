def is_prime(n):
    """Повертає True, якщо n є простим числом."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True
 
introduced = input("Введіть ціле число: ")
 
if introduced.lstrip('-').isdigit():
    number = int(introduced)
    if is_prime(number):
        print(f"Число {number} є простим.")
    else:
        print(f"Число {number} не є простим.")
else:
    print("Помилка: введено некоректне значення.")