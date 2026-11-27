# class Dog:
#     def __init__(self, name):
#         self.name = name

#     def bark(self):
#         print(f"{self.name}: 汪!")

# dog = Dog("小白")
# dog.bark()


class Person:
    def __init__(self, name, age):
        self.info = {
            "name": name,
            "age": age
        }

    def intro(self):
        print(f"{self.info['name']}: {self.info['age']}")

age = Person("Daniel", 20)
age.intro()