import day1

def find_tree_squares(forest):
    width = len(forest)
    count = 0
    for n in range(1, width+1):
        for x in range(width-n):
            for y in range(width-n):
                #skip if not a tree
                if forest[x][y] == ".":
                    continue
                #check for tree square of width n
                if forest[x+n][y] == "#" and forest[x+n][y+n] == "#" and forest[x][y+n] == "#":
                    count += 1
    return count

def find_rotated_tree_squares(forest):
    width = len(forest)
    count = 0
    for n in range(1, width+1):
        for x in range(width-n):
            for y in range(width-n):
                for rot in range(n):
                    if forest[x][y+rot] == "#" and forest[x+n-rot][y] == "#" and forest[x+n][y+n-rot] == "#" and forest[x+rot][y+n] == "#":
                        count += 1
    return count

if __name__ == "__main__":
    forest = day1.read_file_to_list("input3.txt", str)
    squares = find_tree_squares(forest)
    rotated_squares = find_rotated_tree_squares(forest)
    print(squares)
    print(rotated_squares)