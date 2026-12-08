class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        p = [1] * n
        front = 0
        rear = n - 1
        while p.count(1) != 1:
            count = 0
            while count < k:
                if p[front] == 1:
                    count += 1
                if count < k:
                    front = (front + 1) % n
            p[front] = 0
            front = (front + 1) % n
        return p.index(1) + 1