import utilities


def main():
    batteries = utilities.inputToListofLists(3)
    joltage = 0
    for bank in batteries:
        drop = len(bank) - 12
        stack = []
        for b in bank:
            while drop > 0 and stack and stack[-1] < b:
                stack.pop()
                drop -= 1
            stack.append(b)
        if drop>0:
                stack = stack[:-drop]

        joltage += int(''.join(stack[:12]))
    #     tens = max(bank[:-1])
    #     t_ind = bank.index(max(bank[:-1]))
    #     sub_list = list (reversed(bank[t_ind:]))
    #     if len(sub_list) > 1:
    #         ones = max(sub_list[:-1])
    #     else:
    #         ones = 0  # Handle case when t_ind is 0 or 1
    #     b_total = int(str(tens)+str(ones))
    #     print("Bank joltage: " + str(b_total))
    #     joltage += b_total
    #find the largest 10's place by looking for the highest number in [0] to [col-1]
    #find the largest 1's place by looking for the highest number in reversed list from [0] to [10's place index]
    print(joltage)


if __name__ == "__main__":
    main()