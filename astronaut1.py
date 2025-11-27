"""
Part 1 of Lab 6
Accept a station file and display using emojis
Author: Saad Siddiqui
When: Thursday, November 20, 2025
"""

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
    
    if char == conversions[0][0]:
        return conversions[0][1]
    elif char == conversions[1][0]:
        return conversions[1][1]
    elif char == conversions[2][0]:
        return conversions[2][1]
    else:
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

def find_astronaut(station_map):
    '''
    Loops through station map to find the coordinates of the astronaut "A"
    returns position, which is a list
    '''
    for i in range(len(station_map)):
        for j in range(len(station_map[i])):
            if station_map[i][j] == "A":
                position = i,j
    return position
    
# Main
def main():
    station_filename = input("Enter casefile name: ")
    station_map = read_station(station_filename)
    print(station_map)
    display_station(station_map)
    position = find_astronaut(station_map)
    print(f"Astronaut is at: {position}")
main()