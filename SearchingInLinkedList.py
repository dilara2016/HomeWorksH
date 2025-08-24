class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp  =self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def search(self,key):
        current = self.head
        position = 0
        while current:
            if current.data == key:
                return f"Node with value {key} found at position{position}"
            current = current.next
            position += 1
        return f"Node with data {key} not found in the list"
    


LinkedList.append(10)
LinkedList.append(20)
LinkedList.append(30)
LinkedList.append(40)
LinkedList.append(50)
LinkedList.append(60)
LinkedList.append(70)
print(LinkedList.search(40))
print(LinkedList.search(90))
