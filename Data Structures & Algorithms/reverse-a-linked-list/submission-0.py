# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        if not head:
            return head
        else:
            prev_node, curr_node = None, head

            while curr_node:
                next_node = curr_node.next #capture the current_node's next pointer
                curr_node.next = prev_node #update current nodes's next to previous next
                prev_node = curr_node #move the previous node forward to current node
                curr_node = next_node #Move the current node forward to next node
            return prev_node
            