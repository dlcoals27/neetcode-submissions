class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        check = ""
        first_window = ""

        if len(s) == 1:
            return 1

        for i in s:
            if i in first_window:
                break
            else:
                first_window +=i

        check = first_window

        i = 0
        while i + len(first_window) < len(s):
            if s[i+len(first_window)] in first_window:
                i+=1
                first_window = first_window[1:]
            else:
                first_window += s[i+len(first_window)]
            if(len(first_window) > len(check)):
                check = first_window

        return len(check)



            

            
            


        
        
                    

            



        
            
        

        