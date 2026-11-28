
from packages.browser_history import Stack

stack = Stack()

stack.push("Google")
stack.push("YouTube")
stack.push("GitHub")

stack.display()

print("Top element:", stack.peek())
print("Stack size:", stack.size())

print("Removed:", stack.pop())

stack.display()
print("Is empty:", stack.is_empty())