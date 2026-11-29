class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        """
        move right if under
        left if over
        """

        l = 0
        base = {}
        
        for letter in s1:
            if letter in base:
                base[letter] +=1
            else:
                base[letter] = 1

        check = {}
        for r in range(len(s2)):
            if s2[r] in check:
                check[s2[r]] +=1
            elif s2[r] not in check:
                check[s2[r]] = 1

            if s2[r] in base:
                while check[s2[r]] > base[s2[r]]:
                    check[s2[l]] -= 1
                    l+=1
            elif s2[r] not in base:
                check = {}
                l = r+1

            if dict(sorted(check.items())) == dict(sorted(base.items())):
                return True

        return False
            
        """
        s1 = ab
        s2 = caab 

        base = {a: 1, b:1}
        {a: 2}

        """

        

        