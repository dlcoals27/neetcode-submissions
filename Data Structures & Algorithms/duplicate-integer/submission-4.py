class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        answer = False
        list = []
        for i in nums:
            if(i in list):
                answer = True
            list.append(i)
        return answer
        