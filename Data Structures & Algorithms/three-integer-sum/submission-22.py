class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        final = []
        
        for k in range(1, len(nums)-1):
            i = 0
            j = len(nums)-1
            while i<k<j:
                if nums[i] + nums[j] + nums[k] < 0:
                    i+=1
                elif nums[i] + nums[j] + nums[k] > 0:
                    j-=1
                else:
                    result.append([nums[i], nums[j], nums[k]])
                    i+=1
        for i in result:
            if i not in final:
                final.append(i)

        return final



