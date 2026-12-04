class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        far_map = defaultdict(int)

        for i, c in enumerate(s):
            far_map[c] = i
        
        index = 0
        farthest = 0
        split = []
        count = 0
        while index < len(s):
            farthest = max(farthest, far_map[s[index]])
            count += 1
            if index == farthest:
                split.append(count)
                count = 0
            
            index += 1
        
        return split
        
