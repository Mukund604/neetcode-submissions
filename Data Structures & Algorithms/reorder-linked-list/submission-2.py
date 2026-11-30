# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    
    def printList(self, nodeList):
        while nodeList:
            print(nodeList.val, end=' ')
            nodeList = nodeList.next
        print()

    def reorderList(self, head: Optional[ListNode]) -> None:
        #Find the middle point to split the list:

        temp = head
        counter = 0

        while temp.next:
            temp = temp.next 
            counter += 1

        slow, fast = head, head
        splitIndex = 0

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
            splitIndex += 1

        list1 = head
        list2 = slow.next

        temp1 = list1
        for i in range(0, splitIndex):
            temp1 = temp1.next
        
        temp1.next = None

        #now we reverse the second list2
        prev = None
        curr = list2
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
    
        list2 = prev

        #now appending:

        mergedList = ListNode(0, None)
        dummy = mergedList


        while list1 and list2:
            #Save the next pointers 

            next1 = list1.next
            next2 = list2.next

            dummy.next =list1
            dummy = dummy.next

            dummy.next = list2
            dummy = dummy.next
        
            list1 = next1
            list2 = next2

            
        dummy.next = list1 if list1 else list2


    



