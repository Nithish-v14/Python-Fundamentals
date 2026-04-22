class Calculator:
    
    def add(self, *numbers):
        total = 0
        for num in numbers:
            total += num
        print("Sum:", total)

c1 = Calculator()

c1.add(5, 10)          # Two numbers
c1.add(1, 2, 3)        # Three numbers
c1.add(4, 5, 6, 7)     # Four numbers