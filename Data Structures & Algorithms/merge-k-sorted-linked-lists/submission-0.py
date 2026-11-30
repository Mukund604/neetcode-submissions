# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []

        for index, list in enumerate(lists):
            heapq.heappush(heap, (list.val, index,list))

        mergedList = ListNode(0)
        dummy = mergedList

        while heap:
            val, index, node = heapq.heappop(heap)
            dummy.next = ListNode(val)
            dummy = dummy.next
            node = node.next
            if node:
                heapq.heappush(heap, (node.val, index, node))
        
        return mergedList.next