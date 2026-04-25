# Лабораторная работа №3


Выполнил студент ИДБ-25-07
## Описание

Очередь работает по принципу **FIFO** - первый добавленный элемент удаляется первым.

Стек работает по принципу **LIFO** - последний добавленный элемент удаляется первым.

Чтобы реализовать очередь через два стека, используются два списка:

1. `stack_in` - принимает новые элементы при добавлении в очередь.
2. `stack_out` - используется для удаления элементов из начала очереди.

Когда нужно удалить или посмотреть первый элемент, данные перекладываются из `stack_in` в `stack_out`. При этом порядок элементов меняется на обратный, и самый первый добавленный элемент оказывается сверху второго стека.

## Реализованные методы

- `enqueue(value)` - добавляет элемент в очередь.
- `dequeue()` - удаляет и возвращает первый элемент.
- `front()` - возвращает первый элемент без удаления.
- `is_empty()` - проверяет, пуста ли очередь.
- `size()` - возвращает количество элементов в очереди.
- `enqueue(value)` - проверка:
  1. значение должно быть целым числом;
  2. значение должно быть больше нуля.

Если пользователь пытается добавить `0`, отрицательное число или нецелое значение, элемент не добавляется в очередь.

## Исходный код

```python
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

```

## Пример вывода

```text
Ошибка: в очередь можно добавлять только положительные числа
Ошибка: в очередь можно добавлять только положительные числа
Первый элемент: 10
Удален элемент: 10
Первый элемент теперь: 20
Текущий размер: 2
Очередь пуста: False
```
