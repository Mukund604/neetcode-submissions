# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        mergedList = ListNode()
        dummyPointer = mergedList

        while list1 and list2:
            l1Val = list1.val
            l2Val = list2.val

            if l1Val > l2Val:
                newNode = ListNode(l2Val, None)
                dummyPointer.next = newNode
                list2 = list2.next
            else:
                newNode = ListNode(l1Val, None)
                dummyPointer.next = newNode
                list1 = list1.next
            dummyPointer = dummyPointer.next
        
        if list1:
            dummyPointer.next = list1
        if list2: 
            dummyPointer.next = list2
        
        return mergedList.next


            
