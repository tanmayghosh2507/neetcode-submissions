class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        n = len(nums)
        if total % 2 == 1:
            return False
        
        target = total // 2
        memo = [[-1] * (target + 1) for _ in range(n+1)] 

        def recursion(index, sub_sum):
            if index >= n or sub_sum > target:
                return False
            
            if sub_sum == target:
                return True

            if memo[index][sub_sum] != -1:
                return memo[index][sub_sum]
            
            memo[index][sub_sum] = recursion(index + 1, sub_sum) or recursion(index + 1, sub_sum + nums[index])
            return memo[index][sub_sum]
    
        return recursion(0, 0)