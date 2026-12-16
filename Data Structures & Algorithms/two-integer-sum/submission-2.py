class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}
        
        for j in range(len(nums)):
            hash[nums[j]] = j
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hash and hash[diff] != i:
                return [i, hash[diff]]
        return []

        
        
            
           



        