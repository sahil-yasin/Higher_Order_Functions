# Author: Sahil
# Author: Sahil
# Topic: Higher-Order Functions in Python (map, filter, lambda, reduce)
import time

def intro(): 
    """
    Higher-Order Functions:
    - Functions that take other functions as arguments or return them.
    - Common examples: map(), filter(), reduce().
    - Often combined with lambda (anonymous functions).
    """
    pass


def map_example():
    """
    map(function, iterable)
     Applies a function to every element in the iterable.
    Returns a map object (convert to list/tuple to view).
    Example: Get cubes of a list.
    """
    def cube(x):
        return x * x * x

    l = [1, 2, 4, 6, 9, 11]
    newl = list(map(cube, l))
    print("Cubes using map:", newl)


def filter_example():
    """
    filter(function, iterable)
     Filters elements of iterable based on a condition (True/False).
     Returns only elements where function returns True.
    Example: Keep values greater than 2.
    """
    def filter_function(a):
        return a > 2

    l = [1, 2, 4, 6, 9, 11]
    newnewl = list(filter(filter_function, l))
    print("Filtered values (>2):", newnewl)


def lambda_example():
    """
    lambda arguments: expression
     Anonymous function, short & used inline.
     Common with map/filter/reduce.
    Example: Square numbers in a list.
    """
    l2 = [2, 5, 3]
    newl2 = list(map(lambda x: x**2, l2))
    print("Squares using lambda + map:", newl2)
    return l2  # return list for reuse in reduce


def reduce_example(l2):
    """
    reduce(function, iterable)
     Repeatedly applies function to iterable elements → single value.
     Example: Sum of list.
    """
    from functools import reduce  # Importing reduce
    rn = reduce(lambda x, y: x + y, l2)
    print("Sum using reduce:", rn)



# Main runner
if __name__ == "__main__": #Ensure it not able to use as module
    print("Please hold on...")
    time.sleep(2)
    map_example()
    filter_example()
    l2 = lambda_example()
    reduce_example(l2)
    #help(intro) Use it to reach intro documentation 
