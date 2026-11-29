class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        result = []

        while left < right:
            summed = numbers[left] + numbers[right]

            if summed > target:
                right -= 1
                continue
            
            elif summed < target:
                left += 1
                continue

            else:
                result.append(left + 1)
                result.append(right + 1)
                return result

        return result

            

