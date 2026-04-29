# DO NOT modify or add any import statements
from support import *

# Name: Tom Ghysen
# Student Number: 49543467
# Favourite Card: Sol ring
# ------------------------------------------------------------------------------
# Define your functions here


def num_hours() -> float:
    """
    Returns the number of hours (as a float) spent of assignment.

    Parameters:
        None

    Returns:
        Returns the number of hours (as a float) spent of assignment.
    """
    return 30.0


def parse_coordinate(coord: str) -> tuple[int, int]:
    """
    Converts 1-indexed coordinate string into a 0-indexed tuple.

    Parameters:
        coord: String in form "x,y"

    Returns:
        tuple[int, int]: zero-indexed tuple in the form (x, y)

    >>> parse_coordinate("1,1")
    (0, 0)
    >>> parse_coordinate("7,0")
    (6, -1)
    """
    x, y = coord.split(",")
    result = (int(x) - 1, int(y) - 1)
    return result


def check_coordinate(coord: str) -> bool:
    """
    Returns True iff <coord> is 2 non-negative digits separated by ",".

    Parameters:
        coord: String containing EXACTLY 2 non-negative digits seperated by ","

    Returns:
        bool: True or False

    >>> check_coordinate('1,1')
    True
    >>> check_coordinate('109')
    False
    >>> check_coordinate('sus')
    False
    >>> check_coordinate('4,2,0')
    False
    """
    if coord.count(",") != 1:
        return False

    x, y = coord.split(",")
    if x.isdigit() and y.isdigit():
        return True

    return False


def get_game_size() -> int:
    """
    Repeatedly prompts the user until they enter a valid game size.
    A valid game size is EXACTLY an integer between 1 and 9, inclusive.

    Parameters:
            None

    Returns:
        int: EXACTLY an integer between 1 and 9 inclusive.
    """
    while True:
        game_size = input(SIZE_PROMPT)
        if game_size.isdigit() and len(game_size) == 1 and int(game_size) in \
        range(1, 10):
            return int(game_size)
        continue


def parse_selection(player_input: str) -> list[tuple[int, int]] | None:
    """
    Parse a string into a sequence of coordinate indexes.

    Parameters:
        player_input: A string of coordinates in the form "x,y"

    Returns:
        None: if a coordinate is not a valid coordinate, determinded via
        check_coordinate()
        list[tuple[int, int]]: A list of tuples containing ints that have
        been parsed via parse_coordinate()

    >>> parse_selection("1,1 2,2 3,3")
    [(0, 0), (1, 1), (2, 2)]
    >>> parse_selection("1,1")
    [(0, 0)]
    >>> parse_selection("1,0 0,1 10 0,1")

    >>> parse_selection("amogus")

    """
    parsed_list = []

    split_coords = player_input.split()
    for x in split_coords:
        if check_coordinate(x) == False:
            return None
        else:
            parsed_list.append(parse_coordinate(x))
    return parsed_list


def check_game_bounds(coordinate_sequence: list[tuple[int, int]],
                      game_size: int) -> bool:
    """
    Function returns True if the follow conditions are True:
    - Number of coords == game_size
    - All coords unique
    - No negative coords
    - Both values in coords <= game_size

    Parameters:
        coordinate_sequence: list[tuple[int,int]]

    Returns:
        bool: True of False

    >>> check_game_bounds([(0,1), (2,2), (0,2)], 3)
    True
    >>> check_game_bounds([(1,1), (2,2), (1,2), (2,1)], 4)
    True
    >>> check_game_bounds([(1,1), (2,2), (1,2), (2,1)], 3)
    False
    >>> check_game_bounds([(1,1), (2,2), (1,1)], 3)
    False
    >>> check_game_bounds([(1,1), (2,2), (3,3)], 3)
    False
    >>> check_game_bounds([(-1,-1), (0,0), (1,1)], 3)
    False
    """
    if len(coordinate_sequence) != game_size:
        return False
    #check coords are unique
    for x in coordinate_sequence:
        if coordinate_sequence.count(x) != 1:
            return False
    #check each element of each tuple is < game_size and >= 0
    for x in coordinate_sequence:
        for y in x:
            if y >= game_size or y < 0:
                return False
    return True


def get_action(game_size: int) -> str:
    """
    Repeatedly prompts user until either a valid coord sequence determined
    via parse_selection() and check_game_bounds() OR special commands are given

    Parameters:
        game_size: int of a valid game size

    Returns:
        string: valid string for gameplay
    """
    while True:
        user_input = input(COMMAND_PROMPT)
        parsed_input = parse_selection(user_input)

        #check if input is valid for gameplay
        if parsed_input and check_game_bounds(parsed_input, game_size):
            return user_input

        elif user_input == QUIT_COMMAND or user_input == "Q":
            return QUIT_COMMAND

        elif user_input == HELP_COMMAND or user_input == "H":
            return HELP_COMMAND

        else:
            print(INVALID_MESSAGE)
            continue


def generate_visible_state(game_size: int) -> tuple[tuple[str]]:
    """
    Generate the intial board in a <game_size> by <game_size> grid of "X"'s

    Parameters:
        game_size: int of a valid game size

    Returns:
        tuple[tuple[str]] with each string containing "X"

    >>> generate_visible_state(1)
    (('X',),)
    >>> generate_visible_state(3)
    (('X', 'X', 'X'), ('X', 'X', 'X'), ('X', 'X', 'X'))
    """
    board_list = []
    row_list = []

    for x in range(game_size):
        row_list.append(HIDDEN)

    for y in row_list:
        board_list.append(tuple(row_list))

    return tuple(board_list)


def is_match(flipped: list[tuple[int, int]],
             hidden: tuple[tuple[str]]) -> str | None:
    """
    Returns a string of values that match in <flipped> and <hidden> OR None

    Parameters:
        flipped: A list of zero-indexed x,y positions
        hidden: The values of all the cards on the board

    Returns:
        string: string of values that match in <flipped> and <hidden>
        None: If no values match return None

    >>> is_match([(0,1), (1,1), (2,1)], (('1', '2', '3'), ('1', '2', '3'),
      ('1', '2', '3')))
    '2'
    >>> is_match([(0,0), (1,2)], (("1", "2", "3"), ("1", "2", "3"),
      ("1", "2", "3")))
    """
    check_list = []

    #get the x,y value from flipped
    for x, y in flipped:
        #go to that x,y value in hidden and append that element
        check_list.append(hidden[x][y])

    for x in check_list:
        #check if all flipped values are identical
        if check_list.count(x) == len(flipped):
            return x

    return None


def peek(board: tuple[tuple[str]], hidden: tuple[tuple[str]],
         flipped: list[tuple[int, int]]) -> tuple[tuple[str]]:
    """
    Returns a copy of the given board where all cards at positions specified in
    <flipped> are flipped faceup.

    Parameters:
        board: tuple[tuple[str]]: use generate_visbile_state() to create a grid
        hidden: tuple[tuple[str]]: board state if all cards faceup
        flipped: list[tuple[int, int]]: x,y coords given by user

    Returns:
        tuple[tuple[str]]: returns a copy of the board where all positions in
        <flipped> are visibile and everything else is "X"

    >>> peek((('X', 'X', 'X'), ('X', 'X', 'X'), ('X', 'X', 'X')),
    (("1","2","3"),("1","2","3"),("1","2","3")), [(0,0), (1,1), (2,2)])
    (('1', 'X', 'X'), ('X', '2', 'X'), ('X', 'X', '3'))
    """
    board_list = []

    for x in board:
        board_list.append(list(x))

    for x, y in flipped:
        board_list[x][y] = hidden[x][y]

    final_board = []
    for x in board_list:
        final_board.append(tuple(x))

    return tuple(final_board)


def display_board(board: tuple[tuple[str]]):
    """
    Prints a game state to the terminal

    Parameters:
        board: tuple[tuple[str]]: the board you want to display

    Returns:
        None
    """
    column_count = len(board[0])
    row_count = len(board)

    header_row = " "
    for x in range(column_count):
        header_row += " " + str(x + 1) + " "
    print(header_row)

    border_row = " " + "+-+" * column_count
    print(border_row)

    for y in range(row_count):
        x_row = str(y + 1)
        row_data = board[y]
        for z in row_data:
            x_row += "|" + z + "|"
        print(x_row)
        print(border_row)


def list_to_tuple(my_list: list[list[str]]) -> tuple[tuple[str]]:
    """
    Converts a list of lists of strings to a tuple of tuples of strings

    Parameters:
        list: list[list[str]]

    Returns:
        tuple[tuple[str]
    """
    result = []

    for x in my_list:
        result.append(tuple(x))
    return tuple(result)


def play_game():
    """
    Setup and play a game of Memory Mash

    Parameters:
        None

    Returns:
        None
    """
    #setup
    print(WELCOME_MESSAGE)
    game_size = get_game_size()
    hidden_board = list_to_tuple(generate_hidden_state(game_size))
    xs_board = generate_visible_state(game_size)
    turn_counter = 0

    while True:

        display_board(xs_board)

        action = get_action(game_size)

        if action == HELP_COMMAND:
            print(HELP_MESSAGE)
            continue

        elif action == QUIT_COMMAND:
            break

        else:
            flipped_cards = parse_selection(action)
            flipped_board = peek(xs_board, hidden_board, flipped_cards)
            display_board(flipped_board)
            turn_counter += 1

            if is_match(flipped_cards, hidden_board):
                xs_board = flipped_board

            #win condition
            if all(x != HIDDEN for y in xs_board for x in y):
                print(f"{WIN_MESSAGE} It took you {turn_counter} moves!")
                break


def main() -> None:
    """
    Repeatedly plays Memory Mash until the user quits.

    Parameters:
        None

    Returns:
        None
    """

    while True:
        play_game()

        play_again = input(AGAIN_PROMPT)
        if play_again == "y" or play_again == "Y":
            continue

        else:
            break


if __name__ == "__main__":
    main()