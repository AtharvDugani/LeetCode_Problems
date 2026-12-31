# LeetCode 217 - Contains Duplicate

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for i in range(len(nums)):
            if nums[i] in seen:
                return True

            seen.add(nums[i])

        return False


# Example 1:
# nums = [1, 2, 3, 1]
# Output: True

# Example 2:
# nums = [1, 2, 3, 4]
# Output: False
