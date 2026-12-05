"""
1. Two Sum (Easy)
Link: https://leetcode.com/problems/two-sum/
Approach: Hash map, store value -> index while iterating
Time: O(n) | Space: O(n)
"""
class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i
