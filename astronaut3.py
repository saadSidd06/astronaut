"""
Part 3 of Lab 6
Allow the astronaut to escape the ship
Author: Saad Siddiqui
When: Friday, November 21, 2025
"""

POSSIBLE_MOVES = ["up", "down", "left", "right"]

# Helper Functions
def read_station(filename):
    """
    Takes chosen .txt file and extract data to reformat
    Returns matrix, which is a list
    """
    text = []
    file = open(filename, 'r')
    for line in file:
        text.append(line)
    file.close()
    for n in range(len(text)):
        text[n] = text[n].replace("\n", "")
    
    matrix = []
    rows = len(text)
    cols = len(text[0])
    for i in range(rows):
        a_row = []
        for j in range(cols):
            a_row.append(text[i][j])
        matrix.append(a_row)
    return matrix

def get_emoji(char):
    """
    Takes in a character and determines the resulting output
    Returns some conversion[m][n], which is a string
    """
    conversions = [
    ['A', '👨'],
    ['#', '🚧'],
    ['*', '🟢'],
    ['E', '🛸']
]
    
    # Letter to emoji
    if char == conversions[0][0]:
        return conversions[0][1]
    elif char == conversions[1][0]:
        return conversions[1][1]
    elif char == conversions[2][0]:
        return conversions[2][1]
    elif char == conversions[3][0]:
        return conversions[3][1]
    
def display_station(station_map):
    '''
    Use get_emoji() to convert station_map into an emoji-based map
    No return
    '''
    for row in station_map:
        a_row = ''
        for col in row:
            a_row += get_emoji(col)
        print(a_row)

def find_something(station_map, character):
    '''
    Loops through station map to find a parsed in character
    returns position, which is a list
    '''
    position = []   # for when we check the contents of position
    for i in range(len(station_map)):
        for j in range(len(station_map[i])):
            if station_map[i][j] == character:
                position = i,j
    if position:    # Makes sure the parsed character actually exists
        return position  
    else:
        return None # as per instructions

def find_astronaut(station_map):
    '''
    Calls the find_something function to find the astronaut denoted "A"
    returns position, which is a list
    '''
    return find_something(station_map, "A")

def find_escape_pod(station_map):
    '''
    Calls the find_something function to find the escape pod denoted "E"
    returns position, which is a list
    '''
    return find_something(station_map, "E")

def get_valid_moves(station_map, pos):
    """
    Checks all the astronauts neighbouring cells to determine and return valid moves
    returns a list of tuples valid_moves
    """
    # Identify variables
    rows_columns = row_column_sum(station_map)
    total_rows = rows_columns[0]
    total_cols = rows_columns[1]
    astronaut_row = pos[0]
    astronaut_col = pos[1]

    # Identify all relevant neighbours
    valid_moves = []

    up_row = []
    if astronaut_row - 1 >= 0 and station_map[astronaut_row -1][astronaut_col] in ("*", "E"):  # if you go up a row, make sure you don't go past the boundary
        up_row = (astronaut_row - 1, astronaut_col)
        valid_moves.append(up_row)

    down_row = []
    if astronaut_row + 1 < total_rows and station_map[astronaut_row + 1][astronaut_col] in ("*", "E"): # if you go down a row, make sure you don't go through the bottom
        down_row = (astronaut_row + 1, astronaut_col)
        valid_moves.append(down_row)

    left_row = []
    if astronaut_col - 1 >= 0 and station_map[astronaut_row][astronaut_col - 1] in ("*", "E"): # if you go to the left, make sure you don't do go through the boundary
        left_row = (astronaut_row, astronaut_col - 1)
        valid_moves.append(left_row)

    right_row = []
    if astronaut_col + 1 < total_cols and station_map[astronaut_row][astronaut_col + 1] in ("*", "E"): # if you go to the right, make sure you don't go through the boundary
        right_row = (astronaut_row, astronaut_col + 1)
        valid_moves.append(right_row)

    return valid_moves

def row_column_sum(matrix):
    """
    Finds the number of rows and columns in a given matrix
    Returns row_sum and col_sum, which are both ints
    """
    row_sum = len(matrix)
    col_sum = len(matrix[0])
    return row_sum, col_sum

def get_move(valid_moves, pos):
    """
    Calculates the move that the player wants the astronaut to take
    Returns converted_move, which is a list
    """
    converted_move = []
    direction = input("Enter move: ")
    direction = direction.lower().strip()
    if direction not in POSSIBLE_MOVES:
        return get_move(valid_moves, pos)   # otherwise nothing gets returned to the function

    if direction == "left":
        converted_move = (pos[0], pos[1] - 1)
    elif direction == "right":
        converted_move = (pos[0], pos[1] + 1)
    elif direction == "up":
        converted_move = (pos[0] - 1, pos[1])
    elif direction == "down":
        converted_move = (pos[0] + 1, pos[1])
    else:
        return get_move(valid_moves, pos)
    
    # Ensure the movement is allowed
    if converted_move not in valid_moves:
        return get_move(valid_moves, pos)   # otherwise nothing gets returned to the function
    return converted_move

def move_astronaut(station_map, pos, converted_move):
    '''
    Make the change in the station map regarding the astronauts position
    No return value
    '''
    station_map[pos[0]][pos[1]] = "*"
    station_map[converted_move[0]][converted_move[1]] = "A"

# Main
def main():
    station_filename = input("Enter casefile name: ")
    station_map = read_station(station_filename)
    display_station(station_map)
    astronaut_position = find_astronaut(station_map)
    escape_pod_position = find_escape_pod(station_map)
    if escape_pod_position != None:
        while astronaut_position != escape_pod_position:
            valid_moves = get_valid_moves(station_map, astronaut_position)
            converted_move = get_move(valid_moves, astronaut_position)
            move_astronaut(station_map, astronaut_position, converted_move)
            display_station(station_map)
            astronaut_position = find_astronaut(station_map)
    else:
        print(f"Critical: station-map shows zero escape pods. Good luck!")
        return

    print('You have reached the escape pod!')
main()