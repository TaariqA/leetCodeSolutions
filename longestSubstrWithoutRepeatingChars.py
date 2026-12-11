class Solution(object):
    def lengthOfLongestSubstring(self, s):
        if len(s) == 0:
            return 0
        p1 = 0
        p2 = 1
        longest_length = 0
        while p2 < len(s):
            if s[p2] not in s[p1:p2]:
                p2 += 1
            else:
                if (p2 - p1) > longest_length:
                    longest_length = (p2-p1)
                p1 += 1
                p2 = p1 + 1
        if (p2 - p1) > longest_length:
            longest_length = (p2-p1)
        return longest_length

            
