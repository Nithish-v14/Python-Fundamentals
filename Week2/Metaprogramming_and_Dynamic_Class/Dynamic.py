Person = type("Person", (), {
    "name": "Nithish",
    "greet": lambda self: print("Hello, my name is", self.name)
})

p = Person()
p.greet()