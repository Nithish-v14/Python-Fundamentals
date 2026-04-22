# Create an empty stack
stack = []

# Push elements
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack after push:", stack)

# Pop element
stack.pop()
print("Stack after pop:", stack)

# Peek (Top element)
print("Top element:", stack[-1])

# Check if empty
print("Is stack empty?", len(stack) == 0)