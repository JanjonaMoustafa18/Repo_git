class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        reversed_num = 0
        temp = x

        while x > 0:
            digit = x % 10
            reversed_num = reversed_num * 10 + digit
            x = x//10
        if temp == reversed_num:
            return True
        else:
            return False


solution = Solution()
num = int(input("Enter a number: "))
print(solution.isPalindrome(num))
