class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head

        while curr:
            length += 1
            curr = curr.next

        # index of node to remove from start, 0-based
        remove_index = length - n

        # remove head
        if remove_index == 0:
            return head.next

        curr = head

        # move to node before the one we remove
        for _ in range(remove_index - 1):
            curr = curr.next

        curr.next = curr.next.next

        return head