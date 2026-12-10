
class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        result = 0
        sign = 1

        # Step 1: Skip leading spaces
        while i < len(s) and s[i] == " ":
            i += 1

        # Step 2: Check the sign
        if i < len(s) and s[i] == '-':
            sign = -1
            i += 1
        elif i < len(s) and s[i] == '+':
            sign = 1
            i += 1

        # Step 3: Process all digits
        while i < len(s) and s[i].isdigit():
            digit = int(s[i])

            # Step 4: Check overflow before updating result
            if result > 214748364 or (result == 214748364 and digit > (7 if sign == 1 else 8)):
                if sign == 1:
                    return 2147483647
                else:
                    return -2147483648

            result = result * 10 + digit
            i += 1

        # Step 5: Return the final number
        return result * sign
