# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        

        node = []
        curr = head

        while curr:
            node.append(curr)
            curr = curr.next
        
        rm_ix = len(node) - n
        if rm_ix == 0:
            return head.next

        node[rm_ix - 1].next = node[rm_ix].next

        #head = [1,2,3,4], n = 2

        return head
