class Solution:
    def isValid(self, s: str) -> bool:
        q = collections.deque()


        for character in s:
            q.append(character)
            if (character == ')' or character == ']' or character == '}') and len(q)==1:
                return False
            if character == ')':
                if q[-2]!='(':
                    return False
                else:
                    q.pop()
                    q.pop()
            if character == '}':
                if q[-2]!='{':
                    return False
                else:
                    q.pop()
                    q.pop()
            if character == ']':
                if q[-2]!='[':
                    return False
                else:
                    q.pop()
                    q.pop()
        if len(q) == 0:
            return True
        else:
            return False





            

            
            




            
        


        


    


            
        