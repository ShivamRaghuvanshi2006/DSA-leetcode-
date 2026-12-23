# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        s1=[]; s2=[]
        while l1: s1.append(l1.val); l1=l1.next
        while l2: s2.append(l2.val); l2=l2.next
        carry=0; head=None
        while s1 or s2 or carry:
            total=carry+(s1.pop() if s1 else 0)+(s2.pop() if s2 else 0)
            head=ListNode(total%10,head); carry=total//10
        return head
