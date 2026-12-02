class Solution(object):
    def fizzBuzz(self, n):
        result = []
        # Fix 1: Start the range at 1 instead of n
        for i in range(1, n + 1):
            # Fix 2: Check 'i' (the current number), not 'n'
            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")
            elif i % 3 == 0:
                result.append("Fizz")
            elif i % 5 == 0:
                result.append("Buzz")
            else:
                result.append(str(i))
        return result

    
        