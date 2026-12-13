
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next != None:
                temp = temp.next
            temp.next = new_node

    def del_node(self, value):
        temp = self.head

        # Case 1: Delete first node
        if temp == None:
            print("List is empty")
            return

        if temp.data == value:
            self.head = temp.next
            return

        # Case 2: Search for the node
        prev = temp
        temp = temp.next

        while temp != None:
            if temp.data == value:
                prev.next = temp.next
                return

            prev = temp
            temp = temp.next

        # Case 3: Value not found
        print("\nValue is not present")

    def display(self):
        temp = self.head
        while temp != None:
            print(temp.data, end=" ")
            temp = temp.next
        print()


# Main program
list1 = LinkedList()

list1.append(Node(10))
list1.append(Node(20))
list1.append(Node(30))
list1.append(Node(40))

print("Original List:")
list1.display()

list1.del_node(10)

print("After Deletion:")
list1.display()

list1.del_node(50)
print("List: ")
list1.display()

