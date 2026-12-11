from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort

algorithms = [
    bubble_sort,
    selection_sort,
    insertion_sort
]

test_cases = [
    [50, 30, 80, 20, 60],
    [5, 4, 3, 2, 1],
    [1, 2, 3, 4, 5],
    [3, 2, 3, 1, 2],
    [1],
    []
]

for algorithm in algorithms:

    for test_case in test_cases:

        array = test_case.copy()

        for operation in algorithm(array):
            pass

        assert array == sorted(test_case)

    print(algorithm.__name__, "passed")
