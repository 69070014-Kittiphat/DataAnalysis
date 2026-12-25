class ArrayStack:
    def __init__(self):
        self.data = list()
        self.size = 0

    def push(self, input_data):
        try:
            if input_data.isdigit():
                input_data = int(input_data)
            elif input_data.replace(".", "", 1).isdigit():
                input_data = float(input_data)
        except (TypeError, ValueError, ArithmeticError, AttributeError):
            pass
        finally:
            self.data.append(input_data)
            self.size += 1

    def pop(self):
        if self.is_empty():
            print("Underflow: Cannot pop data from an empty list")
            return None
        self.size -= 1
        return self.data.pop()

    def is_empty(self):
        return self.size == 0

    def get_stack_top(self):
        if self.is_empty():
            print('Underflow: Cannot get stack top from an empty list')
            return None
        return self.data[-1]

    def get_size(self):
        return self.size

    def print_stack(self):
        print(self.data)

n = int(input())
m = int(input())
stock = ArrayStack()
for _ in range(m):
    stock.push(input())

groups = [ArrayStack() for _ in range(n)]
for i in range(m):
    groups[i%n].push(stock.pop())
for i , group in enumerate(groups , start=1):
    print(f"Group {i}: " , end='')
    print(*group.data , sep=", ")