class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def grow(self, amount):
        self.age += amount
        return self.age


a = Pet("Барсик", 16)
b = Pet("Мурка", 13)

print(a.name, a.age)
print(b.name, b.age)
print(a.grow(4))
print(a.age, b.age)
