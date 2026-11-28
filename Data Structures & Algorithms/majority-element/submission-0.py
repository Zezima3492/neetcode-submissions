class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashMap = {}
        majority = len(nums)/2
        for i in nums:
            if i not in hashMap:
                hashMap[i] = 1
            else: 
                hashMap[i] += 1

        for el, count in hashMap.items():
            if count > majority:
                return el       

        