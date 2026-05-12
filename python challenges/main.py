Board = {'7': ' ', '8': ' ', '9': ' ',
         '4': ' ', '5': ' ', '6': ' ',
        '1': ' ', '2': ' ', '3': ' ' }

Board_keys = []

for key in Board:
    Board_keys.append(key)

def Board_display(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])

def gameplay():
    turn = 'X'
    count = 0

    for i in range(10):
        Board_display(Board)
        print("It's your turn, " +turn+ "Move to which place?")

        move = input()

        if Board[move] == ' ':
            Board[move] = turn
            count += 1
        else:
            print("That place is already filled. Pick another place")
            continue

        if count >= 5:
            if Board['7'] == Board['8']== Board['9'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['4'] == Board['5']== Board['6'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['1'] == Board['2']== Board['3'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['1'] == Board['4']== Board['7'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['2'] == Board['5']== Board['8'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['3'] == Board['6']== Board['9'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['1'] == Board['5']== Board['9'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break
            elif  Board['3'] == Board['5']== Board['7'] != ' ':
                Board_display(Board)
                print('\n GAme over. \n')
                print('***** ', + turn + "won. ****")
                break

        if count == 9:
            print("\n Game Over. \n")
            print("It's a tie")
        
        if turn == 'X':
            turn = 'O'
        else:
            turn = 'X'

    play_again = input("Do you want to play again? (y/n)").lower()
    if play_again == 'y':
        for key in Board_keys:
            Board[key] = " "
        gameplay()

if __name__ == "__main__":
    gameplay()