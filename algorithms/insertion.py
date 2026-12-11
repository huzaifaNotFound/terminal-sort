def insertion_sort(array):

    n = len(array)

    for i in range(1, n):

        j = i

        while j > 0:

            yield {
                "type": "compare",
                "indices": (j - 1, j)
            }

            if array[j - 1] <= array[j]:
                break

            array[j - 1], array[j] = (
                array[j], array[j - 1]
            )

            yield {
                "type": "swap",
                "indices": (j - 1, j)
            }

            j -= 1

    yield {
        "type": "sorted",
        "indices": tuple(range(n))
    }