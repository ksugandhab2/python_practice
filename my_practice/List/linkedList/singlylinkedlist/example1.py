class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#first node as head

head = Node(10)

#link second node

head.next=Node(20)

#Third Node

head.next.next=Node(30)

#Fourth Node

head.next.next.next=Node(40)

temp = head

while temp is not None:
    print(temp.data, end=" ")
    temp=temp.next
        