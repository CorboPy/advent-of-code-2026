import sys
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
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
    # I couldn't think of how to add this into count_squares, so part 2 uses a different approach

    # open the file into a 2D array of characters
    with open(file, 'r') as f:
        data = f.read().splitlines()
        forest = np.array([list(line) for line in data])

    # get the coordinates of all the trees in the forest
    tree_coords = []
    rows, cols = forest.shape
    for i in range(rows):
        for j in range(cols):
            # Check if the current position is a tree
            if forest[i, j] == '#':
                # append its position
                tree_coords.append((i, j))

    count = 0
    squares = [] # to keep track of squares we have already counted 

    # for each tree coordinate
    for x, y in tree_coords: 

        # use numpy to calculate the vector from the tree to the other trees
        vectors = np.array(tree_coords) - np.array([x, y])

        for dx, dy in vectors:
            # Skip zero vector 
            if dx == 0 and dy == 0:
                continue

            # Calculate the coordinates of the other possible corners of the square
            x1, y1 = x, y
            x2, y2 = int(x + dy), int(y - dx)
            x3, y3 = int(x + dx + dy), int(y + dy - dx)
            x4, y4 = int(x + dx), int(y + dy)

            # sort the coordinates of the verticies to avoid counting duplicate squares
            square_coords = sorted([[x1, y1], [x2, y2], [x3, y3], [x4, y4]])

            # check if the other three corners are also trees
            if (x2,y2) in tree_coords and (x3,y3) in tree_coords and (x4,y4) in tree_coords:

                # check if we have already counted this square
                if square_coords not in squares:
                    squares.append(square_coords)
                    count += 1

    print(f"Answer to part 2: {count}")

def main():
    # given map of all trees in the forest, 
    # count number of times that four trees occur exactly at the four corners of a grid-aligned square

    # i.e. count number of squares made by trees in the forest

    # a '#' is a tree, a '.' is empty ground

    count_squares('puzzle_input.txt')

    count_rotated_squares('puzzle_input.txt')

if __name__ == "__main__":
    main()