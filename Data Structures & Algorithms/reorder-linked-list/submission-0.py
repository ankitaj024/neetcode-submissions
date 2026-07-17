class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next or not head.next.next:
            return 

        # Phase 1: Find the middle node
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Phase 2: Split and Reverse the second half
        second = slow.next
        slow.next = None

        prev = None
        curr = second

        while curr:
            nxt = curr.next  
            curr.next = prev
            prev = curr
            curr = nxt

        # Phase 3: Interleave the two halves
        first = head 
        second = prev

        while second:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2