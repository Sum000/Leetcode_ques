class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # brute force approach

        # num_map = {}
        # for i in range(len(nums1)):
        #     num_map[nums1[i]] = i

        # res = [-1] * len(nums1)

        # for j in range(len(nums2)):
        #     if nums2[j] not in num_map:
        #         continue

        #     for k in range(j + 1, len(nums2)):
        #         if nums2[k] > nums2[j]:
        #             idx = num_map[nums2[j]]
        #             res[idx] = nums2[k]
        #             break

        # return res

        # optimal approach

        num_map = {}
        for i in range(len(nums1)):
            num_map[nums1[i]] = i

        next_nums2 = [-1] * len(nums2)

        stack = []

        for i in range(len(nums2) - 1, -1, -1):

            while stack and stack[-1] <= nums2[i]:
                stack.pop()

            if stack:
                next_nums2[i] = stack[-1]

            stack.append(nums2[i])

        res = [-1] * len(nums1)

        for i in range(len(nums2)):
            if nums2[i] not in num_map:
                continue

            idx = num_map[nums2[i]]
            res[idx] = next_nums2[i]

        return res
