class node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class linked_list:
    def __init__(self):
        self.head = node()
        self.size = 0

    def append(self, data):
        new_node = node(data)

        cur = self.head
        while cur.next != None:
            cur = cur.next

        cur.next = new_node
        self.size += 1

    def insert(self, data, index):
        if index > self.length() or index < 0:
            print("Index out of range")
            return

        cur_node = self.head
        for _ in range(index):
            cur_node = cur_node.next

        new_node = node(data)
        new_node.next = cur_node.next
        cur_node.next = new_node
        self.size += 1


    def calculate_sum(self):
        total=0
        cur= self.head.next
        while cur != None :
            total += cur.data
            cur = cur.next
        return total

    def reverse(self):
        num= None
        cur = self.head.next
        while cur != None:
            nt= cur.next
            cur.next = num
            num=cur
            cur=nt
        self.head.next=num

    def isEqual(self,other):
        a=self.head.next
        s= other.head.next
        while a != None and s != None:
             if a.data !=s.data :
                 return False
             a= a.next
             s=s.next 

        return a is None and s is None

    def length(self):
        return self.size

    def display(self):
        elems = []

        cur_node = self.head
        while cur_node.next != None:
            cur_node = cur_node.next
            elems.append(cur_node.data)
        print(elems)

    def get(self, index):
        if index >= self.length():
            print("Error, index out of range!")
            return

        cur_node = self.head
        cur_indx = 0

        while True:
            cur_node = cur_node.next
            if cur_indx == index:
                return cur_node.data
            cur_indx += 1

    def erase(self, index):
        if index >= self.length():
            print("Error, index out of range!")
            return

        cur_indx = 0
        cur_node = self.head

        while True:
            last_node = cur_node
            cur_node = cur_node.next

            if cur_indx == index:
                last_node.next = cur_node.next
                return
            cur_indx += 1

    def findLowestValue(self):

        cur = self.head
        cur = cur.next
        min_value = cur.data

        while cur != None:

            if cur.data < min_value:
                min_value = cur.data
            
            cur = cur.next
            
        
        return min_value
        

l = linked_list()

l.append(1)
l.append(6)
l.append(5)
l.append(3)
print (l.calculate_sum())
l.display()
l.reverse()
l.display()

l2= linked_list()
l2.append(3)
l2.append(5)
l2.append(6)
l2.append(1)
print(l.isEqual(l2))
l.isEqual(l2)

