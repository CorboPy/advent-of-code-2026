import numpy as np

def main():
    # How far will the robots current program take it?

    # Load in data
    with open("puzzle_input.txt", "r") as f:
        data = f.read()
    program = list(data)
    # print(program, type(program))

    # Set up the cycle
    cycle = ['r', 'o', 'y', 'g', 'b', 'v']
    # print(cycle, len(cycle),'\n')

    distance_travelled = 0
    for waypoint in program:
        # find the index of the current waypoint in the cycle
        index = cycle.index(waypoint)

        if index == 0:
            distance_travelled += len(cycle)
        else:
            distance_travelled += index

        # print(index, distance_travelled, cycle)

        # Reset cycle to the current waypoint
        cycle = cycle[index:] + cycle[:index]
        

    print(f'Answer to part 1: {distance_travelled}')




    ### part 2 - optimising the program for max distance travelled ###
    
    # Set up the starting distances for each waypoint (probably could have done this in a more elegant way but oh well)
    start_r = {'o':1, 'y':2, 'g':3, 'b':4, 'v':5, 'r':6}
    start_v = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
    start_b = {'v':1, 'r':2, 'o':3, 'y':4, 'g':5, 'b':6}
    start_g = {'b':1, 'v':2, 'r':3, 'o':4, 'y':5, 'g':6}
    start_y = {'g':1, 'b':2, 'v':3, 'r':4, 'o':5, 'y':6}
    start_o = {'y':1, 'g':2, 'b':3, 'v':4, 'r':5, 'o':6}

    # Set up the ordered list of waypoints maximising distance travelled
    ordered_programs = ['r', 'v', 'b', 'g', 'y', 'o']

    # how many unqiue waypoints do we have?
    unique_waypoints, counts = np.unique(program, return_counts=True)

    # make dictionary of waypoints and their counts
    waypoint_counts = dict(zip(unique_waypoints, counts))
    waypoint_counts_ordered = {k: waypoint_counts.get(k, np.int64(0)) for k in ordered_programs}

    distance_travelled = 0
    prev_waypoint = 'r'
    for waypoint in waypoint_counts_ordered:

        # check if the waypoint has any counts, if not move on to the next waypoint
        if waypoint_counts_ordered[waypoint] == 0:
            continue
        else:
            # if it does, add the distance from the previous waypoint to the current waypoint
            if prev_waypoint == 'r':
                distance_travelled += start_r[waypoint]
            elif prev_waypoint == 'v':
                distance_travelled += start_v[waypoint]
            elif prev_waypoint == 'b':
                distance_travelled += start_b[waypoint]
            elif prev_waypoint == 'g':
                distance_travelled += start_g[waypoint]
            elif prev_waypoint == 'y':
                distance_travelled += start_y[waypoint]
            elif prev_waypoint == 'o':
                distance_travelled += start_o[waypoint]
            waypoint_counts_ordered[waypoint] -= 1

        # add 6 to the distance travelled for each waypoint until we have run out of that waypoint
        while waypoint_counts_ordered[waypoint] > 0:
            distance_travelled += 6
            waypoint_counts_ordered[waypoint] -= 1

        # track the previous waypoint for the next iteration
        prev_waypoint = waypoint

    print(f'Answer to part 2: {distance_travelled}')




if __name__ == "__main__":
    main()