class Node: #you cannot have LL without the node defined 
    def __init__(self, val):
        self.val = val
        self.next =None

class LinkedList:
    
    def __init__(self):
        self.head =None

    
    def get(self, index: int) -> int:
        curr = self.head
        i=0

        while curr:
            if i == index:
                return curr.val
            curr=curr.next
            i += 1
        
        return -1        

    def insertHead(self, val: int) -> None:
        new_node =Node(val)
        new_node.next=self.head
        self.head=new_node        

    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
        
        curr.next = new_node        

    def remove(self, index: int) -> bool:

        if not self.head: #cases when index doesnt exist
            return False
        
        if index == 0: # case when removing the head
            self.head = self.head.next
            return True
        
        # case when removing middle node
        curr = self.head
        i=0
        while curr and i< index-1 :
            curr =curr.next
            i += 1
        
        if not curr or not curr.next:
            return False
        
        curr.next =curr.next.next
        return True
        

    def getValues(self) -> List[int]:
        result = []
        curr = self.head

        while curr:
            result.append(curr.val)
            curr=curr.next
        
        return result
        
