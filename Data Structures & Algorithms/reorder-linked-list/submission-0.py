# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        prev = slow.next = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        curr, curr2 = head, prev
        while curr2:
            tmp1, tmp2 = curr.next, curr2.next
            curr.next = curr2
            curr2.next = tmp1
            curr, curr2 = tmp1, tmp2





        

        
