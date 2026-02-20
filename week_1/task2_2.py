class Solution:
    def roman_to_int(self, S: str) -> int:
        num = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        s = S.upper()
        n = len(s)
        if 1 <= n <= 15:
            for i in range(n):
                if i < n-1 and num[s[i]] < num[s[i+1]]:
                    total -= num[s[i]]
                else:
                    total += num[s[i]]
            return total
        else:
            return f"{False}\nEnter in range [1:15] letter"


s1 = Solution()
value = input("Enter roman number: ")
print(s1.roman_to_int(value))
