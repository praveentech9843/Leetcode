class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        a = []
        for i in asteroids:
            while a and a[-1] > 0 and i < 0:
                if a[-1] < abs(i):
                    a.pop()
                elif a[-1] == abs(i):
                    a.pop()
                    break
                else:
                    break
            else:
                a.append(i)
        return a