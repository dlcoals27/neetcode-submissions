class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        map = {}
        for i, num in enumerate(numbers):
            if (target-num) not in map:
                map[target-num] = i
        
        result = []
        for i, num in enumerate(numbers):
            if num in map and map[num]!=i:
                result.append(i)
                result.append(map[num])
                break

        result.sort()
        x, y = result
        x, y = x+1, y+1
        result = [x, y]
        return result


                
        