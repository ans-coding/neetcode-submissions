class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums)-1
        mid = (start+end)//2
        pivot = 0
        while(end!=start):
            mid = (start+end)//2
            if(nums[end] < nums[mid]):
                start = mid+1
            else:
                end = mid
        pivot = start
        if nums[pivot] <= target <= nums[-1]:
            start = pivot
            end = len(nums) - 1
        else:
            start = 0
            end = pivot - 1

        while(start <= end):
            mid = (start+end)//2
            if(nums[mid] == target):
                return mid
            if(target < nums[mid]):
                end = mid-1
            else:
                start = mid+1
        return -1
            
            