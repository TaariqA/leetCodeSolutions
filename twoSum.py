'''
came back to this problem a little more than a year later,
pivoted to python, and improved the solution with a better time
complexity. Goes to show that there is always room for improvement.
'''
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        count = 0
        complement = 0
        while count < len(nums):
            complement = target - nums[count]
            if complement in seen:
                return [seen.get(complement), count]
            seen[nums[count]] = count
            count += 1 
