from DS.linked_list import linked_list,node
import copy
# @author TASTAOUTE Mohamed

# node that contains data and the pointer of  the next,previos node
class doubly_node (node):
    def __init__(self,data, previos,next):
        super().__init__(data,next)
        self.previos = previos
    def has_previos(self):
        if(self.previos == None) :return False
        return True
class doubly_linked_list():
    def __init__(self):
        self.header = doubly_node(None,None,None)
        self.tail = self.header
        self.started = False

    def add(self,data):
        if (self.started == False ):
            self.header.data = data
            self.started = True
            return self.header

        new_node = doubly_node(data,self.tail,None)
        self.tail.next = new_node
        self.tail = new_node
        return self.tail

    def pop(self):
        if not self.started :
            return False
        data = copy.copy(self.tail.data)
        if (self.header == self.tail):
            self.started = False
            self.tail.data = None
            return data
        self.tail = self.tail.previos
        self.tail.next = None

        return data

    def push(self,data):
        if self.started == False :
            return self.add(data)
        self.header.previos = doubly_node(data,None,self.header)
        self.header = self.header.previos
        return self.header

    def shift(self):
        if (self.started == True):
            data = self.header.data
            if self.header.next == None :
                self.started = False
                self.header.data = None
                return data
            self.header = self.header.next
            self.header.previos = None
            return data

        return False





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

    def remove(self,ele : doubly_node):
        trav = self.header
        if trav == ele:
            data = trav.data
            if (trav.next != None):
                self.header=trav.next
                self.header.previos = None
                return data
            trav.data = None
            self.started = False
            return data
        while(trav!= ele):
            trav = trav.next
        data = trav.data

        if trav.next  != None : trav.next.previos = trav.previos
        trav.previos.next = trav.next
        return data
    def remove_by_data(self,data):
        return self.remove(self.find_by_data(data))

    def show (self):
        trav = self.header
        while (trav != None):
            print(trav)
            trav = trav.next
