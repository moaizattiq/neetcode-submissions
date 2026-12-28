# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        ## check how long the list
        curr=head
        length=0
        while curr:
            curr=curr.next
            length += 1
        ## check when is the same node from the start
        node_from_start=length-n
        ##check if head is one to remove
        if node_from_start == 0:
            head=head.next
            return head
        ## loop again till we reach the code then just remove
        p=head
        count=0
        while count < node_from_start-1:
            p=p.next
            count += 1
        p.next=p.next.next
        return head
        
        
        


        