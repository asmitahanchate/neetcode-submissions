class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        left = 0
        right = len(people) - 1

        result = []
        while left <= right:
            if people[left] + people[right] == limit:
                result.append([people[left], people[right]])
                left += 1
                right -= 1
            elif people[left] + people[right] < limit:
                result.append([people[left], people[right]])
                left += 1
                right -= 1
            elif people[left] + people[right] > limit:
                if people[right] <= limit:
                    result.append(people[right])
                right -= 1
        return len(result)



