class Solution:
    def minWindow(self, s: str, t: str) -> str:

        l = 0
        check = {}
        base = {}
        minimum = float("inf")
        answer = ""

        for letter in t:
            if letter in base:
                base[letter] += 1
            else:
                base[letter] = 1

        have = 0
        need = len(base)

        for r in range(len(s)):
            if s[r] in check:
                check[s[r]] += 1
            else:
                check[s[r]] = 1

            if s[r] in base and check[s[r]] == base[s[r]]:
                have += 1

            while have == need:
                if r - l + 1 < minimum:
                    minimum = r - l + 1
                    answer = s[l:r+1]

                check[s[l]] -= 1

                if s[l] in base and check[s[l]] < base[s[l]]:
                    have -= 1

                l += 1

        return answer