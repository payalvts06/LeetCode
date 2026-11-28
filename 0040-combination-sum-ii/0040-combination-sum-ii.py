class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans=[]
        candidates.sort()
        def combosum(start,curr,remaining):
            if remaining == 0:
                ans.append(curr[:])
                return
            for i in range(start,len(candidates)):
                if i >start and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>remaining:
                    break
                curr.append(candidates[i])
                combosum(i+1,curr,remaining-candidates[i])
                curr.pop()
        combosum(0,[],target)
        return ans