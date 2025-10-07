from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        number_checked = {}

        for i, num in enumerate(nums):
            difference = target - num

            # Check if that difference already in the dict
            if difference in number_checked:
                # return the stored index and current index
                print(f"Found {difference} at index {number_checked[difference]}")
                return [number_checked[difference], i]
            else:
                # If not, store the current number with its index
                number_checked[num] = i


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    sol = Solution()
    result = sol.twoSum(nums, target)
    print("Result:", result)
