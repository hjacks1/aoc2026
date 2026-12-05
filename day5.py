import day1
from math import floor

def new_append(append_by):
    def append(value):
        if value == 0:
            value = append_by
        else:
            value = int(str(value)+str(append_by))
        return value
    return append

def new_mult(mult_by):
    def mult(value):
        value *= mult_by
        return value
    return mult

def new_div(div_by):
    def div(value):
        value = floor(value / div_by)
        return value
    return div

def new_replace(A, B):
    def replace(value):
        value = int(str(value).replace(str(A), str(B)))
        return value
    return replace

def new_octal():
    def octal(value):
        value = int(oct(value)[2:])
        return value
    return octal

def new_bksp():
    def bksp(value):
        if value == 0:
            return value
        if value < 10:
            return 0
        value = int(str(value)[:-1])
        return value
    return bksp

def generate_button_functions(buttons):
    button_functions = []
    for button in buttons:
        if button == "oct":
            button_functions.append(new_octal())
        elif button == "bksp":
            button_functions.append(new_bksp())
        elif "*" in button:
            multiplier = int(button[1:])
            button_functions.append(new_mult(multiplier))
        elif "/" in button:
            divider = int(button[-1:])
            button_functions.append(new_div(divider))
        elif "->" in button:
            A, B = button.split("->")
            button_functions.append(new_replace(int(A), int(B)))
        else:
            button_functions.append(new_append(int(button)))
    return button_functions

def generate_all_combinations(item_list):
    combinations = []
    for i in range(-1, len(item_list)): #combination starting with each item
        if i == -1:
            combinations.append([])
            continue
        for j in range(-1, len(item_list)): #check every SECOND item
            if j == -1:
                combinations.append([item_list[i]]) #only item 1
                continue
            for k in range(-1, len(item_list)): #check every THIRD item
                if j == -1:
                    combinations.append([item_list[i], item_list[j]]) #2 items only
                    continue
                combinations.append([item_list[i], item_list[j], item_list[k]])
    return combinations

def calculate_score(combination):
    val = 0
    for button_function in combination:
        val = button_function(val)
    return val

def part1(buttons):
    button_functions = generate_button_functions(buttons)
    button_combinations = generate_all_combinations(button_functions)
    found_numbers = []
    for combination in button_combinations:
        found_numbers.append(calculate_score(combination))
    unique_numbers = set(found_numbers)
    print(sum(unique_numbers))


if __name__ == "__main__":
    buttons = day1.read_file_to_list("input5.txt", str)
    buttons = [button.translate(str.maketrans('', '', '[]')) for button in buttons]
    part1(buttons)