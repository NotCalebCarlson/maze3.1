# pyright: reportExplicitAny=false, reportAny=false
from flags import process_flags, flag
import random


EXAMPLE_MAZE: list[list[str]] = [['#', '#', '#', '#', '#'], ['#', 'S', ' ', 'E', '#'], ['#', '#', '#', '#', '#']]
EXAMPLE_MAZE_STRING: str= "###\n#S#\n# #\n#E#\n###\n"
EXAMPLE_MAZE_SOLVED: str= "###\n#S#\n#.#\n#E#\n###\n"


def maze_to_string(maze: list[list[str]]) -> str:
    """ If given a nested list representation of a maze, it will convert that list into a string.
    Args:
        maze: the nested list representation of the maze.
    Returns:
        A string representation of the maze.
    >>> maze = generate(3, 5)
    >>> maze_to_string(maze) == EXAMPLE_MAZE_STRING
    True
    """

    string: str = ""
    for y in range(len(maze[0])):
        for x in range(len(maze)):
            string += maze[x][y]
        string += "\n"
    
    return string


def generate(width: int, height: int) -> list[list[str]] | int:
    """ This function will generate a maze based off of the given dimensions.
    Args:
        width: The width of the maze (minimum value of 3)
        height: The height of the maze (minimum value of 5)
    Returns:
        A nested list representing the generated maze.
    >>> generate(3, 5) == EXAMPLE_MAZE
    True
    """

    if width < 3 or height < 5:
        print("Error! Minimum maze size is 3x5!")
        return -1

    width = width + (1 - width % 2)
    height = height + (1 - height % 2)
    maze_state: list[list[str]] = [[" " for _ in range(height)] for _ in range(width)]
    maze_state[1][1] = "S"
    maze_state[-2][-2] = "E"

    for y in range(height):
        maze_state[0][y] = "#"
    for y in range(height):
        maze_state[-1][y] = "#"
    for x in range(width):
        maze_state[x][0] = "#"
    for x in range(width):
        maze_state[x][-1] = "#"

    wall_intersections: list[tuple[int, int]] = []

    for x in range(2, width-1, 2):
        for y in range(2, height-1, 2):
            wall_intersections.append((x, y))

    while len(wall_intersections) > 0:
        random_index: int = random.randint(0, len(wall_intersections) - 1)
        intersection: tuple[int, int] = wall_intersections.pop(random_index)
        direction: tuple[int, int] = random.choice([
            (1, 0), # Right
            (0, -1), # Down
            (-1, 0), # Left
            (0, 1) # Up
        ])

        seek_x: int = intersection[0]
        seek_y: int = intersection[1]
        cell: str = maze_state[seek_x][seek_y]

        while cell != "#":
            maze_state[seek_x][seek_y] = "#"
            seek_x += direction[0]
            seek_y += direction[1]
            cell = maze_state[seek_x][seek_y]

    return maze_state
    

@flag("-g", [int, int, str])
def generate_and_save(width: int, height: int, target_file: str, should_print: bool = True) -> int:
    r""" This function will generate a maze based off of the given size, saving the maze to a text file.
    Args:
        width: The width of the maze (minimum value of 3)
        height: The height of the maze (minimum value of 5)
        target_file: Where to save the maze when finished.
    >>> generate_and_save(3, 5, 'doctest-maze.txt')
    0
    >>> file = open('doctest-maze.txt', 'r')
    >>> file.read() == EXAMPLE_MAZE_STRING
    True
    """

    raise Exception

    maze: list[list[str]] | int = generate(width, height)
    # Returning early if problems were encountered within the function 'generate()'
    if isinstance(maze, int):
        return maze

    if should_print:
        print(maze_to_string(maze))

    with open(target_file, 'w') as file:
        _ = file.write(maze_to_string(maze))

    return 0


if __name__ == "__main__":

    process_flags()