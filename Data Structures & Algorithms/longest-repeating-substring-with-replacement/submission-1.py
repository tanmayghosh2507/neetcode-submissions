class Solution:
    def characterReplacement(self, s: str, k: int) -> int:   
        n = len(s)     
        index_map = defaultdict(list)
        for i, c in enumerate(s):
            index_map[c].append(i)
        
        ans = 0
        for index_arr in index_map.values():
            left = 0
            for right in range(len(index_arr)):
                cost = index_arr[right] - index_arr[left] - right + left
                while cost > k:
                    left += 1
                
                ans = max(ans, min(n, right - left + k + 1))

        return ans