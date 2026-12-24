from typing import Generic, TypeVar, List

T = TypeVar('T')

class Stack(Generic[T]):
    def __init__(self):
        self._items: List[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __str__(self):
        return f"Stack({self._items})"
# Stack of integers
int_stack = Stack[int]()
int_stack.push(10)
int_stack.push(20)
print(int_stack)
print(int_stack.peek())
print(int_stack.pop())
print(int_stack.is_empty())
print(int_stack.size())

str_stack = Stack[str]()
str_stack.push("Hello")
str_stack.push("World")
print(str_stack)
print(str_stack.peek())
print(str_stack.pop())
print(str_stack.is_empty())
print(str_stack.size())

empty_stack = Stack[int]()
try:
    empty_stack.pop()
except IndexError as e:
    print("Error:", e)
