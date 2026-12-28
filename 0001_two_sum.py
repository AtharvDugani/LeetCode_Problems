# LeetCode 1 - Two Sum

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            required = target - nums[i]

            if required in seen:
                return [seen[required], i]

            seen[nums[i]] = i


# Example:
# nums = [2, 7, 11, 15]
# target = 9
# Output: [0, 1]
