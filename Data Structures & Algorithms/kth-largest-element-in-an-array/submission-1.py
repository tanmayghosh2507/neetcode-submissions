import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Option 1: Using Heap
        # heap = []
        # for num in nums:
        #     if len(heap) >= k and heap[0] > num:
        #         continue
            
        #     heapq.heappush(heap, num)
        #     while len(heap) > k:
        #         heapq.heappop(heap)
        
        # return heap[0]

        # Option 2: Using pivot index
        pivot = nums[0]
    
        # [2,3,1,5,4]
        # pivot = 2
        # [2,3,]
        # large_index = 1, curr_index = 2 -> 2 1 3 5 4, large_index = 2, curr_index = 2
        # swap(pivot_index, large_index - 1)

        def quickSelect(l, r):
            pivot = nums[l]
            large_index = l
            for i in range(l, r):
                if nums[i] > pivot:
                    continue
                else:
                    nums[i], nums[large_index] = nums[large_index], nums[i]
                    large_index += 1
            
            nums[r], nums[large_index] = nums[large_index], nums[r]
            
            if large_index > k:
                return quickSelect(l, large_index - 1)
            elif large_index < k:
                return quickSelect(large_index + 1, r)
            else:
                return nums[large_index]
            
        
        return quickSelect(0, len(nums) - 1)