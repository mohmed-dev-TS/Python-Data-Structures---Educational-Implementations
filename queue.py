from DS.doubly_linked_list import doubly_linked_list

class queue :
    def __init__(self):
        self.queue = doubly_linked_list()

    def enqueue(self,data):
        return self.queue.add(data)
    def dequeue(self):
        return self.queue.shift()
    def remove(self,data):
        return self.queue.remove_by_data(data)
    def get_by_data(self,data):
        return self.queue.find_by_data(data).data

