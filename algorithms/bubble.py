def bubble_sort(array):

    n = len(array)

    for i in range(n-1):

        swapped = False
        for j in range(n - i - 1):

            yield{
                "type":"compare",
                "indices": (j, j-1)
            }

            if array[j] > array[j-1]:

                array[j], array[j-1] = (array[j-1], array[j])

                swapped = True

                yield{
                    "type": "swap",
                    "indices":(j, j-1)
                }

        yeild{
            "type":"sorted",
            "indices": (n - i-1,)
        }

        if not swapped:
            break

    yeild{
        "type":"sorted",
        "indices": tuple(range(n))
    }