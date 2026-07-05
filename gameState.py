import random


board = [' ']* 9
def getUp(i):
    if i > 2 : return board[i - 3]
    return None

def  getDown(i):
    if i < 6 : return board[i + 3]
    return None

def getRight(i):
    if (i + 1) % 3 == 0: return None
    return board[i + 1]

def getLeft(i):
    if i % 3 == 0: return None
    return board[i-1]

def getTL(i):
    if i < 4: return None
    return board[i - 4]

def getBR(i):
    if i > 4: return None
    return board[i + 4]

def getTR(i):
    if i % 3 == 0 or i < 2: return None
    return board[i - 2]

def getBL(i):
    if i % 3 == 2 or i > 6: return None
    return board[i + 2]

def checkUniformity(array):
    ref = array[0]
    for i in range(len(array)):
        if array[i] != ref:
            return False
    return True
def checkrow(i):
    row = [getLeft(i), board[i], getRight(i)]
    if checkUniformity(row) and row[0] != ' ':
        return True
    
def checkcol(i):
    col = [getUp(i), board[i], getDown(i)]
    if checkUniformity(col) and col[0] != ' ':
        return True
def checkdiag(i):
    diag1 = [getTL(i), board[i], getBR(i)]
    diag2 = [getTR(i), board[i], getBL(i)]
    if (checkUniformity(diag1) and diag1[0] != ' ') or (checkUniformity(diag2) and diag2[0] != ' '):
        return True
def getGameState():
    for i in range(3,6):
        if checkcol(i):
            return board[i]
    for i in range(1,10,3):
        if checkrow(i):
            return board[i]
    if checkdiag(4):
        return board[4]
    return -1
def checkIfMoveValid(i):
    if board[i] == ' ': return True
    return False
def gameLoop():
    gameover = False
    while not gameover:
        for i in range(0,7,3):
            print("| " + board[i] + " " + board[i+1] + " " + board[i + 2] + " |")
        move = int(input("Enter index of move: "))
        while not checkIfMoveValid(move):
            move = int(input("Enter new index of move: ")) 
        board[move] = "X"
        if getGameState() != -1:
            print(getGameState() + " won!")
            gameover = True
        botmove = random.randint(0,8)
        while not checkIfMoveValid(botmove):
            botmove = random.randint(0,8)
        board[botmove] = "O"