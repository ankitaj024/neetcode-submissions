class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def backtrack(start_idx, current_path, current_sum):
            if current_sum == target:
                result.append(current_path.copy())
                return 

            if current_sum > target:
                return 

            for i in range(start_idx, len(candidates)):
                if i > start_idx and candidates[i] == candidates[i-1]:
                    continue

                current_path.append(candidates[i])

                backtrack(i + 1, current_path , current_sum + candidates[i])

                current_path.pop()

        backtrack(0, [], 0)
        return result