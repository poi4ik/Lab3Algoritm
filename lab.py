class QueueWithStacks:
    def __init__(self):
        self.stack_in = []
        self.stack_out = []

    def enqueue(self, value):
        if not isinstance(value, int):
            print("Ошибка: в очередь можно добавлять только целые числа")
            return

        if value <= 0:
            print("Ошибка: в очередь можно добавлять только положительные числа")
            return

        self.stack_in.append(value)

    def dequeue(self):
        if self.is_empty():
            print("Очередь пуста")
            return None

        self._move_elements()
        return self.stack_out.pop()

    def front(self):
        if self.is_empty():
            print("Очередь пуста")
            return None

        self._move_elements()
        return self.stack_out[-1]

    def _move_elements(self):
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())

    def is_empty(self):
        return len(self.stack_in) == 0 and len(self.stack_out) == 0

    def size(self):
        return len(self.stack_in) + len(self.stack_out)



queue = QueueWithStacks()

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(-5)
queue.enqueue(0)
queue.enqueue(30)

print(f"Первый элемент: {queue.front()}")
print(f"Удален элемент: {queue.dequeue()}")
print(f"Первый элемент теперь: {queue.front()}")
print(f"Текущий размер: {queue.size()}")
print(f"Очередь пуста: {queue.is_empty()}")
