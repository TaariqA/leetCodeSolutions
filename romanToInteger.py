class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        p1 = 0
        p2 = 1
        result = 0
        roman_val = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        while p1 < len(s):
            if (p2 < len(s) and roman_val[s[p1]] < roman_val[s[p2]]):
                result += (roman_val[s[p2]] - roman_val[s[p1]])
                p1 += 2
                p2 += 2
            elif p1 < len(s):
                result += roman_val[s[p1]]
                p1 += 1
                p2 += 1
        return result
            
