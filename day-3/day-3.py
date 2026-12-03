import numpy as np

def count_squares(file):
    # counts the number of squares made by trees in the forest

    # open the file into a 2D array of characters
    with open(file, 'r') as f:
        data = f.read().splitlines()
        forest = np.array([list(line) for line in data])

    # count the number of squares
    # a square can be any size and is defined by four trees at the corners of a grid-aligned square
    count = 0
    rows, cols = forest.shape
    for size in range(1, min(rows, cols)): # try all possible square sizes, where size is the length of the side of the square
        count_per_size = 0

        # Try every possible top-left corner that would allow a square of the current size to fit in the forest
        for i in range(rows - size):
            for j in range(cols - size):

                # Check if the current position is the top-left corner of a square
                if (forest[i, j] == '#' and
                    forest[i, j + size] == '#' and
                    forest[i + size, j] == '#' and
                    forest[i + size, j + size] == '#'):
                    count += 1
                    count_per_size += 1

        print(f"Number of squares of size {size}: {count_per_size}")

    print(f"Answer to part 1: {count}")

def count_rotated_squares(file):
    # now, we want to coubt the number of grid-aligned squares AND rotated squares

    # open the file into a 2D array of characters
    with open(file, 'r') as f:
        data = f.read().splitlines()
        forest = np.array([list(line) for line in data])

    # count the number of rotated squares
    # a rotated square is defined by four trees at the corners of a square that is not aligned with the grid


def main():
    # given map of all trees in the forest, 
    # count number of times that four trees occur exactly at the four corners of a grid-aligned square

    # i.e. count number of squares made by trees in the forest

    # a '#' is a tree, a '.' is empty ground

    count_squares('puzzle_input.txt')

    count_rotated_squares('test_data.txt')

if __name__ == "__main__":
    main()