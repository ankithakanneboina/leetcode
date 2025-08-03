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
    def get_length(self):
        count=0
        itr=self.head
        while itr:
            count+=1
            itr=itr.next
        return count
        
    def insert_at_beg(self,data):
        node=Node(data,self.head)
        self.head=node
    
li=linkedlist()
#li.print()
li.head=Node(1)
second=Node(2)
third=Node(3)
li.head.next=second
second.next=third
li.print()
li.insert_at_beg(4)
li.print()