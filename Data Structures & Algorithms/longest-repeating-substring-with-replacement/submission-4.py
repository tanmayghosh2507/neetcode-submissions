class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s:
            return 0

        freq_map = defaultdict(int)
        max_freq = 0
        result = 0
        start = 0
        
        for end, c in enumerate(s):
            freq_map[c] += 1
            max_freq = max(max_freq, freq_map[c])

            if (end-start+1) - max_freq > k:
                freq_map[s[start]] -= 1
                start += 1
            
            result = max(result, end-start+1)

        return result