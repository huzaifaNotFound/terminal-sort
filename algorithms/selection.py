def selection_sort(array):

    n = len(array)

    for i in range(n-1):

        min_index = i

        for j in range(i+1, n):

            yield{
                "type": "compare",
                "indices": (min_index, j)
            }

            if array[j] < array[min_index]:
                min_index = j

        if min_index != i:

            array[i], array[min_index] = (
                array[min_index], array[i]
            )

            yield {
                "type": "swap",
                "indices": (i, min_index)
            }

        yield{
            "type": "sorted",
            "indices": (i,)
        }

    yield{
        "type": "sorted",
        "indices": tuple(range(n))
    }
