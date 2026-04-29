class Solution:
    def extract_digits(self, n: int) -> list:
        
        digits = []
        while n > 0:
            digit = n % 10
            digits.append(digit) 
            n = n // 10

        return digits

    def isHappy(self, n: int, seen: set = None) -> bool:

        if n == 1:
            return True

        if not seen:
            seen = set()

        digits = self.extract_digits(n)
        _sum = sum([num * num for num in digits])
        
        if _sum in seen:
            return False
        
        seen.add(_sum)

        return self.isHappy(_sum, seen)
