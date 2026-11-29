class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        if len(s) == 1:
            return 1

        res = 0

        l, r = 0, 0
        check = {}
        value = 0

        while r< len(s):
            if s[r] in check:
                check[s[r]] += 1
            elif s[r] not in check:
                check[s[r]] = 1
            
            value = sum(i for i in check.values())

            while value - max(check.values()) > k:
                l+=1
                check[s[l-1]]-=1
                value = sum(i for i in check.values()) 
            res = max(res, value)

            r+=1

        return res
                
            
            







            
            
                        
                
            





        
    


        