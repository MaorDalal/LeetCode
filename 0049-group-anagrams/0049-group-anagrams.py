class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups= {}
        for word in strs:
            key="".join(sorted(word)) #return string
            if key not in groups:
                groups[key]=[] #first time word
                groups[key].append(word) 

            else:
                 groups[key].append(word)
        return list(groups.values()) 

        