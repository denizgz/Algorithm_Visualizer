import random
def selection_sort(lst: list) -> list:
    steps = []
    for i in range(len(lst)):
        min_val = lst[i]
        min_idx = i
        for j, value in enumerate(lst[i+1:], start=i+1):
            if value < min_val:
                min_val = value
                min_idx = j
            steps.append((list(lst), i, min_idx))
        lst[i], lst[min_idx] = lst[min_idx], lst[i]
    return steps

lst = [random.randint(0, 10) for _ in range(10)]           
steps = selection_sort(lst)
print(f"Sorted in {len(steps)} steps")

