class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sort = {}
        for i in nums:
            if i in sort:
                sort[i] +=1
            else:
                sort[i] = 1

        result = []
        i = 0
        while i<k:
            max = 0
            to_add = 0
            for number, check in sort.items():
                if check >=max:
                    max = check
                    to_add = number  
            result.append(to_add)
            del sort[to_add]
            i+=1
        return result



        