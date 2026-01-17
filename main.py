class Person:
    def __init__(self, name, age):
        self.name = name
        self.age_value = age  # Властивість для зберігання віку

    def show_age(self):
        """Метод для виведення віку"""
        print(f"Вік особи {self.name}: {self.age_value} років")

class Driver(Person):
    def __init__(self, name, age, license_number):
        # Використовуємо super() для успадкування імені та віку від Person
        super().__init__(name, age)
        # Додаткова унікальна властивість для водія
        self.license_number = license_number

    def drive(self):
        print(f"Водій {self.name} (посвідчення №{self.license_number}) розпочав рух.")

# --- Тестування коду ---

# Створюємо звичайну особу
human = Person("Олексій", 30)
human.show_age()

# Створюємо водія (успадковує методи Person)
driver = Driver("Андрій", 25, "AB123456")
driver.show_age()  # Метод успадковано від батьківського класу
driver.drive()     # Власний метод класу Driver