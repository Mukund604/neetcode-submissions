# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []

        n = len(lists)

        for i in range(n):
            currList = lists[i]
            while currList:
                heapq.heappush(heap, currList.val)
                currList = currList.next
        
        mergedList = ListNode(0)
        dummy = mergedList

        while heap:
            currHeap = heapq.heappop(heap)
            dummy.next = ListNode(currHeap)
            dummy = dummy.next

        return mergedList.next
            
            