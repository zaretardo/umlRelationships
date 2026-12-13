class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age


person1 = Person("Lina", 20)

print("Name:", person1.name)
print("Age:", person1.get_age())

# get_age() safely accesses the private age
