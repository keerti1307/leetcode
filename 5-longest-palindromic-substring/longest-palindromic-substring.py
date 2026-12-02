class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = ""
        for i in range(len(s)):
            for j in range(i,len(s)):
                sub = s[i:j+1]
                sub1 = sub[::-1]
                if sub == sub1:
                    if len(sub) > len(longest):
                        longest = sub
        return longest
