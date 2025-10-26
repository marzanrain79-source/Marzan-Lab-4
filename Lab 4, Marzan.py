class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    def remove_beginning(self):
        if self.head is None:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    def remove_at_end(self):
        if self.head is None:
            return None
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data

        temp = self.head
        while temp.next.next:
            temp = temp.next
        removed_data = temp.next.data
        temp.next = None
        return removed_data

    def remove_at(self, data):
        if self.head is None:
            return None

        if self.head.data == data:
            removed_data = self.head.data
            self.head = self.head.next
            return removed_data

        prev = self.head
        current = self.head.next

        while current:
            if current.data == data:
                removed_data = current.data
                prev.next = current.next
                return removed_data
            prev = current
            current = current.next

        return None


ll = LinkedList()
ll.head = Node(10)
second = Node(20)
third = Node(30)
ll.head.next = second
second.next = third

print("Original list:")
ll.display()

print("\nRemoved from beginning:", ll.remove_beginning())
ll.display()

print("\nRemoved from end:", ll.remove_at_end())
ll.display()

print("\nRemoved specific (20):", ll.remove_at(20))
ll.display()