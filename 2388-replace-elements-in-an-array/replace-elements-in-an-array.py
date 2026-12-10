class Solution(object):
    def arrayChange(self, nums, operations):
        final = {}
        for old, new in reversed(operations):
            final[old] = final.get(new, new)
        return [final.get(old, old) for old in nums]

