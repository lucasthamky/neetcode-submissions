class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        left = 0
        right = len(nums) - 1
        k = len(nums) - k
        
        def partition(arr, left, right):
            i = left
            j = left
            while i != right:
                if arr[i + 1] < arr[left]:
                    temp = arr[i + 1]
                    arr[i + 1] = arr[j + 1]
                    arr[j + 1] = temp
                    j += 1

                i += 1
            arr[left], arr[j] = arr[j], arr[left]
            return j

        while True:
            l = partition(nums, left, right)
            if l == k :
                return nums[l]

            if k < l:
                right = l - 1
                
            if k > l:
                left = l + 1
                


    