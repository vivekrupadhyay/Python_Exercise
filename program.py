from collections import Counter

def top_k_frequent(nums, k):
    count = Counter(nums)                      # {1: 3, 2: 2, 3: 1}
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in count.items():
        buckets[freq].append(num)              # buckets[3]=[1], buckets[2]=[2], buckets[1]=[3]

    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result


print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))   # [1, 2]