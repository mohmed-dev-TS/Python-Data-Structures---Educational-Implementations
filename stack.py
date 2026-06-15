from DS.linked_list import linked_list

class stack :
    def __init__(self):
        self.store = linked_list()

    def set(self,data):
        return self.store.push(data)
    def get(self):
        return self.store.shift()

    def remove(self,data):
        return self.store.remove_by_data(data)

    def get_by_data(self,data):
        return self.store.find_by_data(data)



