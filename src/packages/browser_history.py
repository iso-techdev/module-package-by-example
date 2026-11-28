
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        print(self.items)
class Browser:
    def __init__(self):
        self.current_page = None
        self.back_stack = Stack()
        self.forward_stack = Stack()

    def visit(self, url):
        if self.current_page is not None:
            self.back_stack.push(self.current_page)

        self.current_page = url
        self.forward_stack = Stack()
        print(f"Current page: {self.current_page}")

    def back(self):
        if self.back_stack.is_empty():
            print("No previous page available.")
        else:
            self.forward_stack.push(self.current_page)
            self.current_page = self.back_stack.pop()
            print("Navigated back.")
            print(f"Current page: {self.current_page}")

    def forward(self):
        if self.forward_stack.is_empty():
            print("No forward page available.")
        else:
            self.back_stack.push(self.current_page)
            self.current_page = self.forward_stack.pop()
            print("Navigated forward.")
            print(f"Current page: {self.current_page}")

    def show_current_page(self):
        if self.current_page is None:
            print("No page is currently open.")
        else:
            print(f"Current page: {self.current_page}")