class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result =[]

        def backtrack(open_count, close_count , current_path):
            if open_count == n and close_count ==n:
                result.append("".join(current_path))
                return 

            if open_count<n:
                current_path.append('(')
                backtrack(open_count+1 ,close_count , current_path)
                current_path.pop()

            if close_count<open_count:
                current_path.append(')')
                backtrack(open_count, close_count+1, current_path)
                current_path.pop()

        backtrack(0,0,[])

        return result

            