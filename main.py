import utils
def play():
    game_p = utils.init_game()
    
    while(True):
        utils.win_card(game_p[1],game_p[2])
        if utils.is_won(game_p[1],game_p[2]) == True:
            prt = utils.wath_won(game_p[1],game_p[2])
            print(prt)
            return

if __name__=="__main__":
    play()
