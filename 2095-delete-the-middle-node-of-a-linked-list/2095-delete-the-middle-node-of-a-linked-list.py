# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head==None or head.next==None:
            return None
        slow=head
        fast=head
        temp=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
        while temp.next!=slow:
            temp=temp.next
        temp.next=slow.next
        slow.next=None
        return head