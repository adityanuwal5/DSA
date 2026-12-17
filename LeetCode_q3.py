# Given a string s, find the length of the longest substring without repeating characters.

class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char_set = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[right])
            max_length = max(max_length, right - left + 1)
        return max_length

a = Solution()
# Example usage:
s = "abcabcbb"
result = a.lengthOfLongestSubstring(s)
print(f"The length of the longest substring without repeating characters in '{s}' is: {result}")