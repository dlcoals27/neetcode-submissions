class Solution:
    def trap(self, height: List[int]) -> int:
        peak = []
        total = 0
        #(0, 7) 8 elements
        if len(height) == 1:
            return 0

        max_i = 0
        list_i = []
        max_j = 0
        list_j = []
        peak = []
        total = 0
    
        for i in range(len(height)):
            if height[i]>=max_i:
                max_i = height[i]
                list_i.append(i)
        for j in range(len(height)-1, -1, -1):
            if height[j]>=max_j:
                max_j = height[j]
                list_j.append(j)
        
        peak = sorted(list(set(list_j + list_i)))
        for i in range(len(peak)-1):
            j = peak[i]
            k = peak[i+1]
            for water in height[j+1:k]:
                total += min(height[j], height[k]) - water
            
        return total

            
        
    

                




            
            

            


            
        