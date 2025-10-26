class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head:
            new_node.next = self.head
            self.head = new_node
        else:
            self.head = new_node
            self.tail = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = new_node

    def search(self, data):
        current_node = self.head
        while current_node:
            if current_node.data == data:
                return True
            else:
                current_node = current_node.next
        return False

    def print_LinkedList(self):
        current_node = self.head
        while current_node:
            print(current_node.data)
            current_node = current_node.next

    def remove_beginning(self):
        if self.head is None:
            print("The list is empty.")
            return None
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data
    
    def remove_at_end(self):
        if self.head is None:
            print("the list is empty.")
            return None
        
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data
        
        current_node = self.head
        while current_node.next.next:
            current_node = current_node.next

        removed_data = current_node.next.data
        current_node.next = None
        return removed_data
    
    def remove_at(self, data):
        if self.head is None:
            print("The list is empty.")
            return None
        
        if self.head.data == data:
            removed_data = self.head.data
            self.head = self.head.next
            return removed_data
        
        current_node = self.head
        while current_node.next:
            if current_node.next.data == data:
                removed_data = current_node.next.data
                current_node.next = current_node.next.next
                return removed_data
            current_node = current_node.next
        print(f"{data} not found in the list.")
        return None


# Example:

sushi_preparation = LinkedList()
sushi_preparation.insert_at_end("Prepare")
sushi_preparation.insert_at_end("Roll")
sushi_preparation.insert_at_beginning("Assemble")
sushi_preparation.print_LinkedList()

# print(sushi_preparation.search("Roll"))
# print(sushi_preparation.search("Mixing"))

# Lab 3 Exercises:
sushi_preparation.remove_at("Prepare")
sushi_preparation.remove_beginning()
sushi_preparation.remove_at_end()
sushi_preparation.print_LinkedList()