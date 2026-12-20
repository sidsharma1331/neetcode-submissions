class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        s = set()
        for i in range(len(nums)-2):
            j, k = i+1, len(nums)-1
            if i>0 and nums[i]==nums[i-1]:
                continue
            while j<k:      
                if nums[i]+nums[j]+nums[k]>0:
                    k-=1
                elif nums[i]+nums[j]+nums[k]<0:
                    j+=1
                else:
                    s.add(tuple([nums[i], nums[j], nums[k]]))
                    j+=1
                    k-=1
                    while nums[j]==nums[j-1] and j<k:
                        j+=1
        return list(s)

        