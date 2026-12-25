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

def is_parentheses_matching(Eq):
    temp = ArrayStack()
    match = True
    for i in Eq:
        if i == '(':
            temp.push(i)
        elif i == ")":
            if temp.is_empty():
                temp.pop()
                match = False
            else:
                temp.pop()
    if not temp.is_empty() or not match:
        print(f"Parentheses in {Eq} are unmatched")
        return False
    print(f"Parentheses in {Eq} are matched")
    return True

Eq = input()
print(is_parentheses_matching(Eq))