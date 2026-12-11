class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        seen = {}
        current = ""
        for string in strs:
            current = ''.join(sorted(string))
            if current in seen:
                seen.get(current).append(string)
            else:
                seen[current] = [string]
        return seen.values()
