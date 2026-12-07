class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = l1
        cur2 = l2
        dummy = ListNode()
        cur3 = dummy
        re = 0
        while cur1 and cur2:
            s = cur1.val + cur2.val + re
            cur3.next = ListNode(s % 10)
            cur3 = cur3.next
            re = s // 10
            cur1 = cur1.next
            cur2 = cur2.next
        while cur1:
            s = cur1.val + re
            cur3.next = ListNode(s % 10)
            cur3 = cur3.next
            re = s // 10
            cur1 = cur1.next
        while cur2:
            s = cur2.val + re
            cur3.next = ListNode(s % 10)
            cur3 = cur3.next
            re = s // 10
            cur2 = cur2.next
        if re != 0:
            cur3.next = ListNode(re)
        return dummy.next