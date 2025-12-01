class Stack:
    def __init__(self):
        self.__stk = []

    def push(self, val):
        self.__stk.append(val)

    def pop(self):
        val = self.__stk[-1]
        del self.__stk[-1]
        return val


class CountingStack(Stack):  # <- рядок 66
    def __init__(self):       # <- має бути відступ після рядка 66
        Stack.__init__(self)  # <- правильно з відступом
        self.__count = 0      # <- правильно з відступом

    def get_counter(self):
        return self.__count

    def pop(self):
        val = Stack.pop(self)
        self.__count += 1
        return val


# Тестування
stk = CountingStack()
for i in range(100):
    stk.push(i)
    stk.pop()
print(stk.get_counter())  # Повинно вивести 100

class Queue:
    def __init__(self):      # <- відступ після class Queue:
        self.__items = []    # <- відступ для всіх методів класу
    
    def enqueue(self, item):
        self.__items.append(item)
    
    def dequeue(self):
        if not self.is_empty():
            return self.__items.pop(0)
        else:
            raise IndexError("Черга порожня")
    
    def front(self):
        if not self.is_empty():
            return self.__items[0]
        else:
            raise IndexError("Черга порожня")
    
    def is_empty(self):
        return len(self.__items) == 0
    
    def size(self):
        return len(self.__items)
    
    def __str__(self):
        return str(self.__items)


# Приклад використання
if __name__ == "__main__":
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print(f"Черга: {q}")
    print(f"Видалено: {q.dequeue()}")
    print(f"Зараз перший: {q.front()}")