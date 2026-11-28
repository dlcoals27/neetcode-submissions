class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 0:
            return 0
        
        nums.sort()
        max = 0
        count = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]+1:
                count+=1
            elif nums[i] == nums[i-1]:
                count = count
            else:
                if count > max:
                    max = count
                count = 0
        if count>max:
            max = count

        return (max+1)
        
            
        