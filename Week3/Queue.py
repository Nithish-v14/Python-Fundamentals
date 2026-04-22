from collections import deque

queue = deque()

queue.append(100)     # Enqueue
queue.append(200)

queue.popleft()       # Dequeue

print(queue)