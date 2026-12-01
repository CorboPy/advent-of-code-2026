import numpy as np

def main():

    # read puzzle input from file
    input = np.loadtxt('puzzle_input.txt',dtype=int)
    print(f'puzzle input (dtype={input.dtype}): {input}')

    # Get unique elements in the array and their counts
    unique, counts = np.unique(input, return_counts=True)

    # sort indexes of counts in descending order 
    indexes = np.argsort(counts)[::-1]

    # sort unique elements by their counts in descending order
    sorted_by_counts = unique[indexes]

    # result for part 1 - multiply the first three elements 
    result_p1 = sorted_by_counts[0] * sorted_by_counts[1] * sorted_by_counts[2]
    print(f'Result part 1: {result_p1}')

    # result for part 2 is just multipling by the last three elements
    result_p2 = sorted_by_counts[-1] * sorted_by_counts[-2] * sorted_by_counts[-3]
    print(f'Result part 2: {result_p2}')

if __name__ == "__main__":
    main()