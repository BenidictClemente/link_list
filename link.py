class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Linkedlist: 
    def __init__(self):
        self.head = None

    def remove_beginning(self):
        if self.head is None:
            return None
        remove_data = self.head.data
        self.head = self.head.next
        return remove_data
    
    def remove_at_end(self):
        if self.head is None:
            return None
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data
        prev = None
        current = self.head
        while current.next:
            prev = current
            current = current.next

            
        prev.next = None
        return current.data
    
    def remove_at(self, data):
        if self.head is None:
            return None

        if self.head.data == data:
            removed_data = self.head.data
            self.head = self.head.next
            return 
        prev = None
        current = self.head
        while current and current.data != data:
            prev = current
            current = current.next

        if current is None:
            return None  # data not found

        prev.next = current.next
        return current.data

    # --- For testing ---
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
    
    