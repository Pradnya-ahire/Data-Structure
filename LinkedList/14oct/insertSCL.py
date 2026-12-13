
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, new_node, pos):

        # Insert first node
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        # Insert at first position
        if pos == 1:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            new_node.next = self.head
            self.head = new_node
            temp.next = self.head

        # Insert at other positions
        else:
            p = 1
            temp = self.head

            while p != pos - 1 and temp.next != self.head:
                temp = temp.next
                p += 1

            new_node.next = temp.next
            temp.next = new_node

    def delete(self, value):

        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        prev = None

        # Delete first node
        if self.head.data == value:

            # Only one node
            if self.head.next == self.head:
                self.head = None
                return

            while temp.next != self.head:
                temp = temp.next

            self.head = self.head.next
            temp.next = self.head
            return

        # Delete other nodes
        prev = self.head
        temp = self.head.next

        while temp != self.head:

            if temp.data == value:
                prev.next = temp.next
                return

            prev = temp
            temp = temp.next

        print("Value is not present in the list")

    def display(self):

        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(Back to Head)")


ll = LinkedList()

ll.insert(Node(10), 1)
ll.insert(Node(20), 2)
ll.insert(Node(30), 3)
ll.insert(Node(40), 4)
ll.insert(Node(50), 5)

print("Original list:")
ll.display()

ll.insert(Node(25), 3)

print("After insertion:")
ll.display()

ll.insert(Node(56), 4)

print("After inserting 56:")
ll.display()

ll.delete(30)

print("After deletion:")
ll.display()
