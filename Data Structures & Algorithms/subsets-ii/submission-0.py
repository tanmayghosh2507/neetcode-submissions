class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result = set()

        def recursion(index, current):
            if index == n:
                result.add(tuple(current))
                return
            
            recursion(index+1, current)
            current.append(nums[index])
            recursion(index+1, current)
            current.pop()
        
        nums.sort()
        recursion(0, [])
        return list(result)