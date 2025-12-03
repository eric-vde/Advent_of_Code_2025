

def inputToListofLists(day):
    filename = f"d{day}_input.txt"
    result = []
    with open(filename, "r") as f:
        for line in f:
            line = line.rstrip('\n')
            if line:  # ignore empty lines
                result.append(list(line))
    return result