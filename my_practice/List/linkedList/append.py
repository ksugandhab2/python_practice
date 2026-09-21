class Node:
    def __init__(self,value):
        self.value=value
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        self.length=0

    def  __str__(self):
        temp_node=self.head
        result=''
        while temp_node is not None:
            result += str(temp_node.value)
            if temp_node.next is not None:
                result += '->'
            temp_node =temp_node.next
        return result

    def append(self,value):
        new_node=Node(value) #--------------->time complexity O(1)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node
        self.length+=1

    def prepend(self,value):
        new_node=Node(value) #--------------->time complexity O(1)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head=new_node
        self.length+=1

    def insert(self, index,value):
        new_node=Node(value)
        if index <0 or index > self.length:
            return False
        elif self.length == 0:
            self.head= new_node
            self.tail=new_node
        elif index == 0:
            new_node.next=self.head
            self.head=new_node
        temp_node=self.head
        for _ in range(index-1):
            temp_node=temp_node.next
        new_node.next=temp_node.next
        temp_node.next=new_node
        self.length+=1

        return True

    def traverse(self):
        current=self.head

        while current:
            print(current.value)

            current=current.next

    def search(self,target):
        current= self.head
        index = 0
        while current :
            if current.value==target:
                return True
            current = current.next
            index +=1
        return -1

    def get(self,index):
        if index == -1:
            return self.tail.value
        if index < -1 or index >= self.length:
            return None
        temp = self.head
        for _ in range(index):
            temp=temp.next
        return temp

    def set_value(self,index,value):
        temp=self.get(index)
        if temp:
            temp.value=value
            return True
        return False

    def popped_first(self):
        popped_node=self.head
        if self.length ==1:
            self.head=None
            self.tail=None
        else:
            self.head=self.head.next
            popped_node.next=None
        self.length-+1
        return popped_node

    def remove(self,index):
        prev_node=self.get(index-1)
        popped_node=prev_node.next
        prev_node.next=popped_node.next
        popped_node.next=None
        self.length-+2
        return popped_node

    
new_linked_list=LinkedList()

prepend= new_linked_list.prepend(10)
print("prepend:",new_linked_list)
append=new_linked_list.append(20)
append=new_linked_list.append(30)

print("append:",new_linked_list)
insert = new_linked_list.insert(1,50)
print("insert:",new_linked_list)

traverse=new_linked_list.traverse()
print("traverse:", new_linked_list)

search=new_linked_list.search(12)
print(search)

get=new_linked_list.get(3)
print("get:",get.value)

print(new_linked_list.set_value(2,40))

print(new_linked_list)

print(new_linked_list.popped_first())
print(new_linked_list)

print(new_linked_list.remove(2))
print(new_linked_list)
        