class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
      
        left_list = [1]
        left = nums[0]
        right_list = [1]
        right = nums[-1]


        for i in range(1, len(nums)):
            
            left_list.append(left)
            left = left*nums[i]

        for j in range(len(nums)-2,-1,-1):

            right_list.append(right)
            right = right*nums[j]

        right_list = right_list[::-1]
        
        list = []
        for i in range(len(left_list)):
            list.append(left_list[i]*right_list[i])
        return list
        