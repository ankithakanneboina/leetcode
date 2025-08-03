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
        itr=self.head
        count=0
        while itr:
            count+=1
            itr=itr.next
        return count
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
    def insert_at_pos(self,index,data):
        if index<0 or index>self.get_length():
            raise Exception("invalid index")
        if index==0:
            self.insert_at_beg(data)
        itr=self.head
        count=0
        while itr.next:
            if count==index-1:
                node=Node(data,itr.next)
                itr.next=node
                break
            count+=1
            

li=linkedlist()
# li.print()
li.head=Node(1)

second=Node(2)
third=Node(3)
li.head.next=second
second.next=third

# li.print()
# li.insert_at_beg(4)
# li.insert_at_end(5)
# li.get_length()
li.insert_at_pos(2,9)

li.print()