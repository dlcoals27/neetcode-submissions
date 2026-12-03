class Solution:
    def isValid(self, s: str) -> bool:
        checks = {'}': '{', ']': '[', ')': '('}

        res = []

        for character in s:
            if res and character in checks and res[-1] == checks[character]:
                res.pop()
            else:
                res.append(character)
        
        if len(res)==0:
            return True
        else:
            return False

            

            
            




            
        


        


    


            
        