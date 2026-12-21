



with open("2015/day_1.txt", mode="r", encoding="utf-8") as file:
    content = file.read().strip()
    print(content)

    # part 1: find what floor do the instructions take Santa.
    answer = 280
    floor = 0
    for c in content:
        if c == "(":
                  floor += 1
        else:
                  floor -= 1
        #print(f"{c=}")
    assert floor == answer
    print(f"{floor=}")

    # part 2: find the position of the first character that causes him to enter the basemenet (-1)
    floor = 0
    for i, c in enumerate(content):
        if c == "(":
                  floor += 1
        else:
                  floor -= 1
        if floor < 0:
                  floor = i + 1
                  break
        print(f"{c=}")
        print(i)
    print(f"{floor=}")

