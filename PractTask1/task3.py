class Calculator:
    """Простий калькулятор з чотирма арифметичними операціями."""
 
    def add(self, a, b):
        result = a + b
        print(f"{a} + {b} = {result}")
        return result
 
    def subtract(self, a, b):
        result = a - b
        print(f"{a} - {b} = {result}")
        return result
 
    def multiply(self, a, b):
        result = a * b
        print(f"{a} * {b} = {result}")
        return result
 
    def divide(self, a, b):
        if b == 0:
            print("Помилка: ділення на нуль!")
            return None
        result = a / b
        print(f"{a} / {b} = {result}")
        return result
 
 
calc = Calculator()
x, y = 12, 4
 
print(f"Числа для обчислень: x = {x}, y = {y}")
calc.add(x, y)
calc.subtract(x, y)
calc.multiply(x, y)
calc.divide(x, y)
calc.divide(x, 0)