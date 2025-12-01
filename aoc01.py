def open_text():
    with open("text.txt", mode="r", encoding="utf-8") as file:
        instruction_list = file.read().split('\n')
    return instruction_list


def turn_left(origin, number):
    next_point = origin - number
    while next_point < 0 :
        next_point = (99 + next_point) +1
    return next_point

def turn_right(origin, number):
    next_point = origin + number
    while next_point > 99 :
        next_point = (next_point - 99) -1
    return next_point

def dial(instruction_list):
    origin = 50
    code = 0
    for instruction in instruction_list :
        if instruction[0] == "L":
            origin = turn_left(origin, int(instruction[1:len(instruction)]))
            if origin == 0:
                code += 1
        if instruction[0] == "R":
            origin = turn_right(origin, int(instruction[1:len(instruction)]))
            if origin == 0:
                code += 1
    return code

print(dial(open_text()))