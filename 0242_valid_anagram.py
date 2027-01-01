# LeetCode 242 - Valid Anagram

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = {}

        for char in s:
            if char in count:
                count[char] += 1
            else:
                count[char] = 1

        for char in t:
            if char not in count:
                return False

            count[char] -= 1

            if count[char] < 0:
                return False

        return True


# Example 1:
# s = "anagram"
# t = "nagaram"
# Output: True

# Example 2:
# s = "rat"
# t = "car"
# Output: False
