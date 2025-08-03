class Node:
    def __init__(self, data , next=None):
        self.data=data
        self.next=next
class linkedlist:
    def __init__(self):
        self.head=None
    def print(self):
        if self.head is None:
            print("Linkedlist is empty")
            return 
        itr=self.head
        lstr=" "
        while itr:
            lstr+= str(itr.data)+"-->"if itr.next else  str(itr.data)
            itr=itr.next
        print(lstr)
    def insert_at_beg(self,data):
        node=Node(data,self.head)
        self.head=node
    def insert_at_end(self,data):
        if self.head is None:
            self.head=Node(data)
        itr=self.head
        while itr.next:
            itr=itr.next
        itr.next=Node(data)
    
li=linkedlist()
# li.print()
li.head=Node(1)

second=Node(2)
third=Node(3)
li.head.next=second
second.next=third

li.print()
# li.insert_at_beg(4)
# li.insert_at_end(5)
# li.get_length()

li.print()