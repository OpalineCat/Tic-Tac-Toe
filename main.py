''' We will make the board using dictionary

in which keys will be the location(i.e : top-left,mid-right,etc.)

and initialliy it's values will be empty space and then after every move

we will change the value according to player's choice of move. '''

theBoard = {'7': ' ' , '8': ' ' , '9': ' ' ,

            '4': ' ' , '5': ' ' , '6': ' ' ,

            '1': ' ' , '2': ' ' , '3': ' ' }

board_keys = []

for key in theBoard:
    board_keys.append(key)

''' We will have to print the updated board after every move in the game and

thus we will make a function in which we'll define the printBoard function

so that we can easily print the board everytime by calling this function. '''

def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])


def game():

    turn = 'x'
    count = 0


    for i in range(10):
        printBoard(theBoard)
        print("It's your turn, " + turn + ".Move to which place?")

        move = input()
        

        if theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1
        else:
            print("That place is aldready filled. \nMove to which place")
            continue


        if count >= 5:
            if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['7'] == theBoard['4'] == theBoard['1'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['8'] == theBoard['5'] == theBoard['2'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['9'] == theBoard['6'] == theBoard['3'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['1'] == theBoard['5'] == theBoard['9'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            elif theBoard['7'] == theBoard['3'] == theBoard['5'] != ' ':

                printBoard(theBoard)
                print("\nGame Over.\n")
                print(" **** " + turn + "won. ****")
                break
            
        if count == 9:
            print("\nGame over.\n")
            print("It's a tie")
            break

        if turn == 'x':
            turn = '0'
        else:
            turn = 'x'

game()