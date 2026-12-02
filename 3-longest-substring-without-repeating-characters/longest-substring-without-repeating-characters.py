class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = []
        max_length = 0

        for char in s:
            while char in seen:
                seen.pop(0)
            seen.append(char)
            max_length= max(len(seen), max_length)
            
        return max_length
