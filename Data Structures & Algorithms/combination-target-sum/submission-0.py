class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(start_idx, current_path , current_sum):
            if current_sum == target:
                result.append(current_path.copy())
                return 

            if current_sum > target:
                return 

            for i in range(start_idx, len(nums)):
                current_path.append(nums[i])

                backtrack(i , current_path , current_sum + nums[i])

                current_path.pop()

        backtrack(0 , [], 0)

        return result 