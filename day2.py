colours = {
        "r":  0,
        "o":  1,
        "y":  2,
        "g":  3,
        "b":  4,
        "v":  5
    }

def read_file_to_variable(fpath):
    data = open(f"inputs/{fpath}").read().strip()
    return data

def get_offset_from_colour(char):
    return colours[char]

def _part_1_solution(instruction):
    index = 0 #starting on r
    for char in instruction:
        colour_offset = index % 6
        colour_code = get_offset_from_colour(char)
        index += (colour_code - colour_offset) % len(colours)
        if colour_code == colour_offset:
            index += 6
    print(index)

def _part_2_solution(instruction):
    colour_counts = [instruction.count(colour) for colour in ["r", "v", "b", "g", "y", "o"]]
    #strip trailing zeros
    while colour_counts and colour_counts[-1] == 0:
        del colour_counts[-1]
    no_of_colours = len(colour_counts)
    print(colour_counts)
    distance = 1
    for colour_index in range(no_of_colours):
        distance += colour_counts[colour_index] * len(colours)
        distance -= 1
    print(distance)

if __name__ == "__main__":
    instruction = read_file_to_variable("input2.txt")
    _part_1_solution(instruction)
    _part_2_solution(instruction)