from itertools import count
from os import remove


class Node:
    def __init__(self, data, next_node=None, prev_node=None):
        self.data = data
        self.next_node = next_node
        self.prev_node = prev_node


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head  # работа с текущей головой
            self.head.prev_node = new_node  # работа с текущей головой
        self.head = new_node
        print(f"Теперь в голове узел с данными {self.head.data}")

    def insert_at_tail(self, data):
        new_node = Node(data)
        if self.head is None:
            # return self.insert_at_head(data)
            self.head = new_node
        else:
            self.tail.next_node = new_node
            new_node.prev_node = self.tail
        self.tail = new_node
        print(f"Теперь в хвосте узел с данными {self.tail.data}")

    def remove_from_head(self):
        removed_node = self.head
        self.head = self.head.next_node
        self.head.prev_node = None
        print(f"Были удалены данные {removed_node.data} из головы списка.\nТеперь голова списка {self.head.data}")
        return removed_node.data

    def remove_from_tail(self):
        removed_node = self.tail
        self.tail = self.tail.prev_node
        self.tail.next_node = None
        print(f"Были удалены данные {removed_node.data} из хвоста списка.\nТеперь хвост списка {self.tail.data}")
        return removed_node.data

    def print_ll_from_head(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_node
        print("Список выведен с начала")

class MyLinkedList(LinkedList):

    def len_ll(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next_node
        return count

    def print_ll_from_tail(self):
        current_node = self.tail
        elements = []
        while current_node is not None:
            elements.append(str(current_node.data))
            current_node = current_node.prev_node
        if elements:
            print('Список в обратном порядке от хвоста к голове: ' + ' <-> '.join(elements))
        else:
            print("Список пуст")

    def insert_at_index(self,index,data):
        length = self.len_ll()
        if index < 0:
            raise IndexError("Индекс не может быть отрицательным")

        if index == 0:
            super().insert_at_head(data)
            return

        if index == length:
            self.insert_at_tail(data)
            return

        if index > length:
            raise IndexError("индекс вне допустимого предела списка")

        new_node = Node(data)
        current = self.head
        for _ in range(index):
            current = current.next_node
        prev_node = current.prev_node
        new_node.next_node = current
        new_node.prev_node = prev_node
        current.prev_node = new_node
        if prev_node:
            prev_node.next_node = new_node
        print(f"Добавлен элемент {data} по индексу{index}")

    def remove_node_index(self,index):
        length = self.len_ll()
        if not self.head or index < 0 or index >= length:
            raise IndexError("Индекс вне допустимого предела списка")
        if index == 0:
            return self.remove_from_head()
        if index == length -1 :
            return self.remove_from_tail()
        current = self.head
        for _ in range(index):
            current = current.next_node

        removed_data = current.data
        prev_node = current.prev_node
        next_node = current.next_node
        if prev_node:
            prev_node.next_node = next_node
        if next_node:
            next_node.prev_node = prev_node
        print(f'Удален элемент {removed_data} по индексу {index}')
        return removed_data

    def remove_node_data(self, data):
        if not self.head:
            print("Список пуст")
            return None
        if self.head.data == data:
            return self.remove_from_head()
        if self.tail and self.tail.data == data and self.head != self.tail:
            return self.remove_from_tail()
        current = self.head
        while current and current.data != data:
            current = current.next_node
        if current:
            removed_data = current.data
            prev_node = current.prev_node
            next_node = current.next_node

            if prev_node:
                prev_node.next_node = next_node
            if next_node:
                next_node.prev_node = prev_node
            print(f"Удален первый найденный элемент с данными: {removed_data}")
            return removed_data
        else:
            print(f"Элемент с данными {data} не найден в списке")
            return None

    def contains_from_head(self,data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next_node
        return False

    def contains_from_tail(self,data):
        current = self.tail
        while current:
            if current.data == data:
                return True
            current = current.prev_node
        return False

    def contains_from(self, data , from_head=True):
        if from_head:
            print(f"Поиск элемента {data} с головы")
            return self.contains_from_head(data)
        else:
            print(f'Поиск элемента {data} с конца')
            return self.contains_from_tail(data)

if __name__ == "__main__":
    my_list = MyLinkedList()
    print('добавление элемента по указанному индексу')
    my_list.insert_at_tail(15)
    my_list.insert_at_head(5)
    my_list.insert_at_tail(25)
    my_list.insert_at_index(0, 1)
    my_list.insert_at_index(4, 30)
    my_list.print_ll_from_head()

    print(f' длина списка: {my_list.len_ll()} ')

    print('печать списка в обратном порядке от хвоста к голове')
    my_list.print_ll_from_tail()
    print('Проверка содержимого:')
    print(f'Список содержит 1 с головы? {my_list.contains_from(1, from_head=False)}')
    print(f'Список содержит 1 с головы? {my_list.contains_from(1)}')

    print(' удаление элемента, по указанному индексу')
    my_list.remove_node_index(0)
    my_list.print_ll_from_head()
    my_list.remove_node_index(3)
    print(f'Длина списка после удаления по индексу: {my_list.len_ll()}')

