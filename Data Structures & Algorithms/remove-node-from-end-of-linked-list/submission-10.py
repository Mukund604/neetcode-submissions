# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #Find the solution form start, which node to delet from start. 

        count = 0
        temp = head
        while temp:
            count += 1
            temp = temp.next
        
        print(f'Counter:{count}')
        indexFromStart = count - n
        print(f'Index to delete from start:{indexFromStart}')

        if count <= 1:
            return None
        
        if indexFromStart == count:
            print("delete last element")
            temp = head
            while temp.next.next:
                temp = temp.next
            temp.next = None
            return head

        if indexFromStart == 0:
            head = head.next
            return head

        temp = head
        for _ in range(0, indexFromStart - 1):
            temp = temp.next

        temp.next = temp.next.next
        return head
            


