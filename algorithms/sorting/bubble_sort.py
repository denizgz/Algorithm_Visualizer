import random

def bubble_sort(lst: list) -> list:
    steps=[]
    for pass_number in range(len(lst)):        # number of passes
        for position in range(len(lst) - 1):   # check neighbors
            left = lst[position]               # left neighbor
            right = lst[position + 1]          # right neighbor
            if left > right:                   # swap if left is greater
                lst[position], lst[position + 1] = lst[position + 1], lst[position]
            steps.append((list(lst), position))
    return steps                                 # return sorted list

lst = [random.randint(0, 10) for _ in range(10)]
steps = bubble_sort(lst)
print(f"Sorted in {len(steps)} steps!")

def find_max(lst: list) -> int:
    largest = lst[0]        # start with first element
    for number in lst:      # go through every number
        if number > largest:  # if bigger than current largest
            largest = number  # update largest
    return largest

lst = [3, 7, 1, 9, 4]
#print(find_max(lst))  

