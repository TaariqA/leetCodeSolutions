# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        num1 = l1.val
        num2 = l2.val
        current1 = l1
        current2 = l2
        multiplier = 10
        while(current1.next or current2.next):
            if current1.next:
                current1 = current1.next
                num1 += current1.val * multiplier
            if current2.next:
                current2 = current2.next
                num1 += current2.val * multiplier
            multiplier *= 10
        solution = num1 + num2
        solution_list = ListNode(solution%10)
        solution //= 10
        head = solution_list
        while solution != 0:
            solution_list.next = ListNode(solution%10)
            solution //= 10
            solution_list = solution_list.next
        return head
