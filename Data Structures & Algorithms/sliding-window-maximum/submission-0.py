class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        if len(res) == 0:
            max = float("-inf")
            for i in nums[:k]:
                if i>max:
                    max = i
            res.append(max)
        
        current_max = max
        for slide in range(k, len(nums)):
            if nums[slide] >= current_max:
                res.append(nums[slide])
                current_max = nums[slide]
            elif nums[slide-k]!=current_max:
                res.append(current_max)
            else:
                check = float("-inf")
                for j in nums[slide-k+1:slide+1]:
                    if j >= check:
                        check = j
                current_max = check
                res.append(current_max)
        return res















            

        