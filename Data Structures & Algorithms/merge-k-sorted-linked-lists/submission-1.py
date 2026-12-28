# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        ##edge case list is empty or None node
        if len(lists) == 0 or lists == None:
            return None
        while len(lists) > 1:
            merged=[]
            for i in range(0,len(lists),2):
                l1 = lists[i]
                if (i+1) < len(lists):
                    l2 = lists[i+1]
                else:
                    l2 =None
                merged.append(self.mergeLists(l1,l2))
            lists=merged
        return lists[0]
    def mergeLists(self, l1,l2):
        dummy = curr = ListNode()
        while l1 and l2:
            if l1.val < l2.val:
                curr.next=l1
                curr=curr.next
                l1=l1.next 
            else:
                curr.next=l2
                curr=curr.next
                l2=l2.next
        if l1:
            curr.next=l1
        if l2:
            curr.next=l2
        return dummy.next
            
                   
        



        