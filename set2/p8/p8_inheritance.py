# Full name: Ma. Jamaica LJ J. Lago
# Section: IV BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: November 22, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name}. I am {self.age} years old."


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # Add the student's course to the introduction from Person.
    def introduce(self):
        return f"{super().introduce()} I study {self.course}."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Add the teacher's subject to the introduction from Person.
    def introduce(self):
        return f"{super().introduce()} I teach {self.subject}."


if __name__ == "__main__":
    print("\nP8 - Inheritance and Polymorphism")
    print("Prepared by: Ma. Jamaica LJ J. Lago")

    student = Student("Ma. Jamaica LJ Lago", 22, "BS Information Technology")
    teacher = Teacher("Carl Patrick Ferrer", 24, "Python Programming")

    # Store Student and Teacher objects in one list.
    people = [student, teacher]

    # Demonstrate polymorphism using a loop.
    for person in people:
        print(f"\n{type(person).__name__}")
        print(person.introduce())


# Explanation:
# Inheritance allows Student and Teacher to reuse the attributes
# and methods of the Person class.
# Both child classes use super() to initialize their name and age.
# Each child class overrides introduce() to provide its own introduction.
# Polymorphism is demonstrated by storing different objects in one list
# and calling introduce() through a loop.
# The same method call produces different results depending on the object.