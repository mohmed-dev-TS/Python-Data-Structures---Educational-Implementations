
# @author TASTAOUTE Mohamed

# node that contains data and the pointer of  the next node

class node :
    def __init__(self,  data ,next  ):
        self.next = next
        self.data = data
    def __str__(self):
        return str(self.data)

    def has_next(self):
        if(self.next == None):
            return False
        return True

class linked_list:
    def __init__(self):
         self.header = node(None,None)
         #this atttribute makes our linked list able to handle the data  "None"
         #and it makes different betwen a linkd list starts with a None data
         # and a linked list doesn't get started yet
         self.started = False

    def get_last_node(self):
        trav = self.header
        if (not self.started): return False
        while (trav.next != None):
            trav = trav.next
        return trav

    def add(self,data):

        if (self.header.data == None and self.header.next == None and self.started == False):
            self.header.data = data
            self.started = True
            return self.header
        new_node = node (data,None)

        tail = self.get_last_node()
        tail.next = new_node
        return new_node
    def pop (self):
        trav = self.header
        if (not self.started) : return False
        if (trav.next == None):

            tail=trav.data
            trav.data = None
            self.started = False
            return tail
        while(trav.next.next != None):
            trav = trav.next
        tail=trav.next.data
        trav.next = None
        return tail
    def push(self,data):
        if self.started == False :
            return self.add(data)
        self.header = node(data,self.header)
        return  self.header

    def shift(self):
        if (self.started == True):
            data = self.header.data
            if self.header.next == None:
                self.started = False
                self.header.data = None
                return data
            self.header = self.header.next

            return data
        return False

    def show (self):
        trav = self.header
        while (  trav != None):
            print(trav)
            trav = trav.next
    def remove(self,ele : node):
        trav = self.header
        if trav == ele:
            data = trav.data
            if (trav.next != None):
                self.header=trav.next
                return data
            trav.data = None
            self.started = False
            return data
        while(trav.next != ele):
            trav = trav.next
        data = trav.next.data
        trav.next = trav.next.next
        return data

    def find_by_data(self,data):
        trav = self.header
        if (not self.started) : return False
        while( trav !=None and  trav.data != data  ):
            if (trav.data == data):
                break
            trav = trav.next
        if(trav== None):
            return False
        return trav

    def remove_by_data(self,data):
        return  self.remove(self.find_by_data(data))

    def is_empty(self):
        return self.started

    def Itirator(self):
        if(self.started == True):
            return self.header
        return False
