class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("Попытка извлечения из пустого стека")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("Попытка просмотра верхнего элемента в пустом стеке")

    def size(self):
        return len(self.items)


def check_balanced_parentheses(string):
    stack = Stack()
    open_parentheses = "([{"
    close_parentheses = ")]}"
    matching_parentheses = {')': '(', ']': '[', '}': '{'}
    for char in string:
        if char in open_parentheses:
            stack.push(char)
        elif char in close_parentheses:
            if stack.is_empty() or stack.pop() != matching_parentheses[char]:
                return "Несбалансированно"
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


input_string = input("Введите строку со скобками: ")
result = check_balanced_parentheses(input_string)
print(result)
