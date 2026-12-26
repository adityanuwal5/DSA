# Reverse Integer
class Solution:
    def reverse(self, x):
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31
        
        result = 0
        negative = x < 0
        x = abs(x)
        
        while x != 0:
            digit = x % 10
            x //= 10
            
            if result > (INT_MAX - digit) // 10:
                return 0
            
            result = result * 10 + digit
        
        return -result if negative else result

a = Solution()
x = 123
result = a.reverse(x)
print(f"The reverse of {x} is: {result}")