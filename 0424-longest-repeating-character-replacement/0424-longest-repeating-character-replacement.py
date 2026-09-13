class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count={} 
        l=0
        maxi=0
        for r in range(len(s)):
            count[s[r]]=count.get(s[r],0) + 1 # for case this is also the first time we count it
            while (r-l +1) - max(count.values()) > k: # more then the swaps 
                count[s[l]]-=1 # removing it from the window
                l+=1
            maxi=max(maxi,r-l+1) # updating best
        return maxi




        