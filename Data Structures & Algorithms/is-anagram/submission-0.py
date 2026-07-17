class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

    # Initialize a list of 26 zeros
        alpha_array = [0] * 26

        for char in s:
        # Map 'a' -> 0, 'b' -> 1, etc.
            alpha_array[ord(char) - ord('a')] += 1

        for char in t:
            alpha_array[ord(char) - ord('a')] -= 1

    # Check if every bucket is empty (0)
        for element in alpha_array:
            if element != 0:
                return False

        return True