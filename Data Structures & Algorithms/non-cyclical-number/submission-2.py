class Solution:
    def square_digits(self, n: int) -> list:
        
        _sum = 0
        while n > 0:
            digit = n % 10
            n = n // 10
            _sum += (digit * digit)

        return _sum

    def isHappy(self, n: int, seen: set = None) -> bool:

        if n == 1:
            return True

        if not seen:
            seen = set()

        _sum = self.square_digits(n)
        if _sum in seen:
            return False
        
        seen.add(_sum)

        return self.isHappy(_sum, seen)
