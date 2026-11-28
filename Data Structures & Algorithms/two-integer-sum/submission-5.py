class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, number in enumerate(nums):
            for j, number_j in enumerate(nums[i+1:]):
                if number + number_j == target:
                    return [i, i+j+1]