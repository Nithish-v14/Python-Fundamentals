class HashMap:
    def __init__(self):
        self.size = 10
        self.map = [None] * self.size

    def hash_function(self, key):
        return key % self.size

    def put(self, key, value):
        index = self.hash_function(key)
        self.map[index] = value

    def get(self, key):
        index = self.hash_function(key)
        return self.map[index]


h = HashMap()

h.put(1, "Apple")
h.put(2, "Banana")
h.put(3, "Mango")

print(h.get(1))
print(h.get(2))
print(h.get(3))