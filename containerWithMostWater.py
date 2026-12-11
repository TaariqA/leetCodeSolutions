class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        p1 = 0
        p2 = len(height) - 1
        max = 0
        while p2 > p1:
            if height[p1] < height[p2]:
                if (p2-p1) * (height[p1]) > max:
                    max = (p2-p1) * (height[p1])
                p1 += 1
            else:
                if (p2-p1) * (height[p2]) > max:
                    max = (p2-p1) * (height[p2])
                p2 -= 1
            
        return max
