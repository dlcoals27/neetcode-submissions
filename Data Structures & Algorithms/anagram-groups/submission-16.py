class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dictionary = {}
        result = []

        for word in strs:
            if "".join(sorted(word)) in dictionary:
                dictionary["".join(sorted(word))].append(word)
            else:
                dictionary["".join(sorted(word))] = [word]

        for test in dictionary.values():
            list = []
            for i in test:
                list.append(i)
            result.append(list)

        return result







            
            

        