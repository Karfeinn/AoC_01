def test():
    with open("test.txt", mode="r", encoding="utf-8") as file:
        instruction_list = file.read().split('\n')
    return instruction_list

def open_text():
    with open("text.txt", mode="r", encoding="utf-8") as file:
        instruction_list = file.read().split('\n')
    return instruction_list


def turn_left(origin, number):
    turn = 0
    if origin == 0 :
        turn -= 1
    next_point = origin - number
    while next_point < 0 :
        next_point = (99 + next_point) +1
        turn += 1
    if next_point == 0 :
        turn += 1
    return next_point,turn

def turn_right(origin, number):
    turn = 0
    next_point = origin + number
    while next_point > 99 :
        next_point = (next_point - 99) -1
        turn += 1
    return next_point, turn

def dial(instruction_list):
    origin = 50
    code = 0
    for instruction in instruction_list :
        if instruction[0] == "L":
            origin, turn = turn_left(origin, int(instruction[1:len(instruction)]))
            code += turn
        if instruction[0] == "R":
            origin, turn = turn_right(origin, int(instruction[1:len(instruction)]))
            code += turn
    return code

print(dial(test()))
print(dial(open_text()))