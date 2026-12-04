import day1

def find_min_instruction_length(barcode):
    for n in range(1, len(barcode)+1): #check each instruction length
        instruction = ["?"]*n
        valid_instruction = True
        for letter_idx in range(len(barcode)):
            letter = barcode[letter_idx]
            instruction_idx = letter_idx % n
            if letter == "?":
                continue
            elif instruction[instruction_idx] == letter:
                continue
            elif instruction[instruction_idx] == "?":
                instruction[instruction_idx] = letter
            else:
                valid_instruction = False
                break
        if valid_instruction:
            return n

def part_1(barcodes):
    barcodes = day1.read_file_to_list("input4.txt", str)
    sum = 0
    for code in barcodes:
        sum += find_min_instruction_length(code)
    print(sum)

if __name__ == "__main__":
    barcodes = day1.read_file_to_list("input4.txt", str)
    part_1(barcodes)
    big_barcode = "".join(barcodes)
    print(find_min_instruction_length(big_barcode))