# Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.

# The overall run time complexity should be O(log (m+n)).

class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        merged = []
        i = j = 0

        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                merged.append(nums1[i])
                i += 1
            else:
                merged.append(nums2[j])
                j += 1

        while i < len(nums1):
            merged.append(nums1[i])
            i += 1
        while j < len(nums2):
            merged.append(nums2[j])
            j += 1

        total_length = len(merged)
        if total_length % 2 == 0:
            mid1 = total_length // 2 - 1
            mid2 = total_length // 2
            return (merged[mid1] + merged[mid2]) / 2.0
        else:
            mid = total_length // 2
            return merged[mid]

b = [1, 2, 3]
c = [4, 5, 6, 7]
a = Solution().findMedianSortedArrays(b, c)
print(a)