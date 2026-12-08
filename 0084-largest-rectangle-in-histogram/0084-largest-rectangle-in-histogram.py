class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        heights = heights + [0]

        stack = []
        ans = 0

        for i in range(len(heights)):

            while stack and heights[i] < heights[stack[-1]]:

                h = heights[stack.pop()]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1] - 1

                area = h * width
                ans = max(ans, area)

            stack.append(i)

        return ans