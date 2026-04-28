class Person:
    count = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.count += 1

    @classmethod
    def get_population(cls):
        return f"Population: {cls.count}"

#lecturer = Person("Josiah", 20)
#hotStudent = Person("Ella", 28)
print(Person.get_population())
#print(lecturer.get_population())