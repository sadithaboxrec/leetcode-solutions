class Solution:
    def isPalindrome(self, x: int) -> bool:
        num_str = str(x)
        digits = []
        for ch in num_str:
            digits.append(ch)

        is_palindrome = True
        i = 0
        j = len(digits) - 1

        while i < j:
            if digits[i] != digits[j]:
                is_palindrome = False
                break
            i += 1
            j -= 1

        if is_palindrome:
            return True
        else:
            return False


sol = Solution()
sol.isPalindrome(121)