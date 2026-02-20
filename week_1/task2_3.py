from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_index = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in num_to_index:
                return [num_to_index[complement], i]

            num_to_index[num] = i

        return []


solution = Solution()
l1 = input("Enter numbers separated by spaces(e. , 2 7 11 15): ")
nums = list(map(int, l1.split()))
target = int(input("Enter target number: "))
print(f"Result : {solution.twoSum(nums, target)}")
