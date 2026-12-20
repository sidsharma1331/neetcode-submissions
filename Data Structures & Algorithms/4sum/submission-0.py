class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        s = set()
        nums.sort()
        for i in range(len(nums)-3):
            for j in range(i+1, len(nums)-2):
                m, n = j+1, len(nums)-1
                while m<n:
                    if nums[i]+nums[j]+nums[m]+nums[n]<target:
                        m+=1
                    elif nums[i]+nums[j]+nums[m]+nums[n]>target:
                        n-=1
                    else:
                        s.add(tuple([nums[i],nums[j],nums[m],nums[n]]))
                        m+=1
                        n-=1
        return list(s)