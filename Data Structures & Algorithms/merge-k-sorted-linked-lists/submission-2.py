# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # heap = []

        # n = len(lists)

        # for i in range(n):
        #     currList = lists[i]
        #     while currList:
        #         heapq.heappush(heap, currList.val)
        #         currList = currList.next
        
        # mergedList = ListNode(0)
        # dummy = mergedList

        # while heap:
        #     currHeap = heapq.heappop(heap)
        #     dummy.next = ListNode(currHeap)
        #     dummy = dummy.next

        # return mergedList.next
        heap = []

        n = len(lists)
        mergedList = ListNode(0)
        dummy = mergedList

        for i in range(n):
            if lists[i]:
                heapq.heappush(heap,[lists[i].val,i, lists[i]])
        
        while heap:
            currVal, index, ref = heapq.heappop(heap)
            nextNode = ref.next 

            dummy.next = ref
            dummy = dummy.next
            if nextNode:
                heapq.heappush(heap, [nextNode.val, index, ref.next])
        
        return mergedList.next
            