class Solution:
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        w = valueDiff + 1
        b = {}
        for i, x in enumerate(nums):
            bid = x // w
            if bid in b:
                return True
            if bid - 1 in b and abs(x - b[bid - 1]) <= valueDiff:
                return True
            if bid + 1 in b and abs(x - b[bid + 1]) <= valueDiff:
                return True
            b[bid] = x
            if len(b) > indexDiff:
                old = nums[i - indexDiff] // w
                del b[old]
        return False