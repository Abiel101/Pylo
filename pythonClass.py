class Person:
    species = "human"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person({self.name}, {self.age}, {self.species})"
    def __str__(self):
        return f"Hi my name is {self.name}, I am {self.age} years old and I am a {self.species}."


abiel = Person("Abiel", 27);

print(abiel)
print(repr(abiel))


