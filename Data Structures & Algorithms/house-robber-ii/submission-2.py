class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        2,9,8,3 | 6
        2,9,10,12 | -
        2 |9,8,3,6
        - |9,9,12,15

        """
        n = len(nums)
        if not nums:
            return 0
        
        if n == 1:
            return nums[0]

        # Including 0th index - can only go to (n-1)th index
        dp_1 = [0] * n
        dp_1[0] = nums[0]
        dp_1[1] = max(nums[0], nums[1])
        for i in range(2, n-1):
            dp_1[i] = max(dp_1[i-1], dp_1[i-2] + nums[i])
        
        # Excluding 0th index - can go till last index
        dp_2 = [0] * n
        dp_2[1] = nums[1]
        for i in range(2, n):
            dp_2[i] = max(dp_2[i-1], dp_2[i-2] + nums[i])
        
        return max(dp_1[n-2], dp_2[n-1])