class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        re = 0

        re = 0
        while x > 0:
            digit = x % 10
            x //= 10
            

            if re > 214748364 or (re == 214748364 and digit > 7):
                return 0

            re = re * 10 + digit
        return re * sign
