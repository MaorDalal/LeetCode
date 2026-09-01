class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap={}
        
        for i,n in enumerate(nums):
            toSum=target-n

            if toSum in hashMap:
                return [hashMap[toSum],i]
            
            hashMap[n]=i
        
        return []
