# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        finalList = ListNode()
        currNode = finalList

        while list1 or list2:
            if list1 and not list2:
                currNode.next = list1
                break
            elif list2 and not list1:
                currNode.next = list2
                break
            elif list1 and list1.val < list2.val:
                currNode.next = list1
                list1 = list1.next
            else:
                currNode.next = list2
                list2 = list2.next
            
            currNode = currNode.next

        return finalList.next
