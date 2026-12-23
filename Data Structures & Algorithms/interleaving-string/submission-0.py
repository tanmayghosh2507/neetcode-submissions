class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        memo = {}

        def check(i1: int, i2: int):
            i3 = i1 + i2

            if i3 == len(s3):
                return True

            if (i1, i2) in memo:
                return memo[(i1, i2)]
            
            res = False
            if i1 < len(s1) and s3[i3] == s1[i1]:
                res = check(i1+1, i2)
            
            if not res and i2< len(s2) and s3[i3] == s2[i2]:
                res = check(i1, i2+1)
            
            memo[(i1, i2)] = res
            return res
            
        return check(0,0)