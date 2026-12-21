class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        res_idx = 0
        res_len = 0

        for i in range(n):
            left = i
            right = i
            while left >= 0 and right < n:
                if s[left] == s[right]:
                    if res_len < right - left + 1:
                        res_len = right - left + 1
                        res_idx = left
                    left -= 1
                    right += 1
                else:
                    break
            
            left = i
            right = i + 1
            while left >= 0 and right < n:
                if s[left] == s[right]:
                    if res_len < right - left + 1:
                        res_len = right - left + 1
                        res_idx = left
                    left -= 1
                    right += 1
                else:
                    break
            
        return s[res_idx:res_idx+res_len]