"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        d={}
        cur1 = head 
        while cur1:
            d[cur1]=Node(cur1.val)
            cur1=cur1.next
        cur1=head
        cur2=d[head]
        while cur1:
            if cur1.next:
                cur2.next=d[cur1.next]
            if cur1.random:
                cur2.random=d[cur1.random]
            cur2=cur2.next
            cur1=cur1.next
        return d[head]






            
        