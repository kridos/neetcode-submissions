# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        newHead = ListNode()

        while curr:
            
            if not newHead.next:
                newHead.next = curr
                curr = curr.next
                newHead.next.next = None

            else:
                temp = newHead.next
                newHead.next = curr
                curr = curr.next
                newHead.next.next = temp
            

        return newHead.next
        