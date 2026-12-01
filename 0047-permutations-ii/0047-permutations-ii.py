class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        nums.sort()
        def permu(index):
            if index==len(nums):
                ans.append(nums[:])
                return
            used=set()
            for i in range(index,len(nums)):
                if nums[i] in used:
                    continue
                used.add(nums[i])
                nums[i],nums[index]=nums[index],nums[i]
                permu(index+1)
                nums[i],nums[index]=nums[index],nums[i]
        permu(0)
        return ans   








        