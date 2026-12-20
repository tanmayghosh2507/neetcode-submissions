class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        for triplet in triplets:
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                triplets.remove(triplet)
                continue
            
            if triplet[0] < target[0] and triplet[1] < target[1] and triplet[2] < target[2]:
                triplets.remove(triplet)
        
        a = False
        b = False
        c = False
        for triplet in triplets:
            if triplet[0] == target[0]:
                a = True
            
            if triplet[1] == target[1]:
                b = True
            
            if triplet[2] == target[2]:
                c = True
        
        return a and b and c
        
