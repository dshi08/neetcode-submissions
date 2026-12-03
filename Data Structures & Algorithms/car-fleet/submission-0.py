class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        paired = sorted(list(zip(position, speed)))

        max = paired.pop()
        fleets = 1
        time = (target - max[0]) / max[1]

        while paired:
            next = paired.pop()
            if next[0] + time*next[1] >= target:
                continue
            else:
                fleets += 1
                max = next
                time = (target - max[0]) / max[1]
        return fleets


        
