# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val

class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or k == 1:
            return head
        slow = head
        fast = head
        prevGroup = None
        newHead = None
        while slow:
            fast = slow
            for i in range(k):
                if fast is None:
                    return newHead if newHead else head
                fast = fast.next
            temp = slow
            prev = fast
            next = None
            while temp != fast:
                next = temp.next
                temp.next = prev
                prev = temp
                temp = next
            if newHead is None:
                newHead = prev
            else:
                prevGroup.next = prev
            prevGroup = slow
            slow = fast
        return newHead
