class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []

        def dfs(start, current_sum, path):
            if current_sum == target:
                result.append(list(path))
                return
            
            for i in range(start, len(candidates)):
                if current_sum + candidates[i] > target:
                    break
                
                if i > start and candidates[i] == candidates[i-1]:
                    continue

                path.append(candidates[i])
                dfs(i+1, current_sum + candidates[i], path)
                path.pop()

        dfs(0, 0, [])
        return result 
                


        