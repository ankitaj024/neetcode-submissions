class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        visited = [False] * len(nums)

        def backtrack(current_path):
            if len(current_path) == len(nums):
                result.append(current_path.copy())

            for i in range(len(nums)):
                if visited[i]:
                    continue

                visited[i] = True
                current_path.append(nums[i])

                backtrack(current_path)

                current_path.pop()
                visited[i] = False

        backtrack([])
        return result