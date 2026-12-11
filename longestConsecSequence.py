class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        numset = set(nums)
        longest = 0
        curr = 1
        for x in numset:
            if (x - 1) in numset:
                continue
            else:
                i = x
                curr = 1
                while (i + 1) in numset:
                    i += 1
                    curr += 1
            if curr > longest:
                longest = curr
        return longest





