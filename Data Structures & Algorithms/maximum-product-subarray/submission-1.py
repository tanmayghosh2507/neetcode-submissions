class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0

        curr_min_prod = 1
        curr_max_prod = 1
        max_prod = nums[0]

        for num in nums:
            temp = curr_min_prod * num
            curr_min_prod = min(curr_min_prod * num, curr_max_prod * num, num)
            curr_max_prod = max(temp, curr_max_prod * num, num)
            max_prod = max(max_prod, curr_max_prod)

        return max_prod