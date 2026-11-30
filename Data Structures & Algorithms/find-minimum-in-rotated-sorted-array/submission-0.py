class Solution:
    def findMin(self, nums: List[int]) -> int:
        def find(l, r):
            mid = l + (r-l)//2
            if nums[mid+1] < nums[mid]:
                return nums[mid+1]
            elif nums[mid+1] > nums[mid] and nums[mid-1] > nums[mid]:
                return nums[mid]
            elif nums[mid+1] > nums[mid] and nums[r] < nums[mid]:
                return find(mid+1, r)
            elif nums[mid+1] > nums[mid] and nums[r] > nums[mid]:
                return find(l, mid-1)
        
        return find(0, len(nums)-1)