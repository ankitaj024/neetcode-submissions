class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        window_count = [0] *26

        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] +=1
            window_count[ord(s2[i]) - ord('a')] +=1

        if s1_count == window_count:
            return True

        left = 0
        for right in range(len(s1), len(s2)):
            right_index = ord(s2[right]) - ord('a')
            window_count[right_index]+=1

            left_index = ord(s2[left]) - ord('a')
            window_count[left_index] -=1

            left+=1

            if s1_count == window_count:
                return True

        return False