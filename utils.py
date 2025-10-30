import random
def create_card(ranc:str,stuie:str) ->dict:
    state = {"ranc":ranc,"stuie":stuie}
    match state["ranc"]:
        case 'J':
            state["value"] = 11
        case 'Q':
            state["value" ] = 12
        case 'K':
            state["value"] = 13
        case 'A':
            state["value"] =14
        case _:
            state["value"] = int(state["ranc"])
    return state

def create_dacs() ->list[dict]:
    ranc = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
    stuie = ['L','T','S','K']
    card_list = []
    for i in ranc:
        for j in stuie:
            card_list.append(create_card(i,j))
    return card_list

def create_p(name:str = 'AI') ->dict:
    player ={"name":name,'hand':[],"win_card":[]}
    return player

def shafel(state) -> None:
    for i in range(1000):
        card_1 = random.randint(0,51)
        card_2 = random.randint(0,51)
        while card_1 == card_2:
            card_2 = random.randint(0,51)
        state[card_1],state[card_2] = state[card_2],state[card_1]
    return None
    
def init_game() ->list:
    p_1 = create_p('haim')
    p_2 = create_p()
    dacs = create_dacs()
    shafel(dacs)
    p_1['hand'].extend(dacs[:26])
    p_2['hand'].extend(dacs[26:])
   
    game_play = [
        dacs,p_1,p_2
    ]
    return game_play

def win_card(p_1,p_2) ->str:
    card_1 = p_1['hand'].pop(0)
    card_2 = p_2['hand'].pop(0)
    if card_1["value"] > card_2["value"]:
        p_1["win_card"].append(card_1)
        p_1["win_card"].append(card_2)
        return "p_1"
    if card_2["value"] > card_1["value"]:
        p_2["win_card"].append(card_1)
        p_2["win_card"].append(card_2)
        return "p_2"
    return "WAR"

def is_won(p_1,p_2) ->bool:
    if p_1['hand'] == [] or p_2['hand'] == []:
        return True
    return False
def wath_won(p_1,p_2) ->tuple:
    if len(p_1["win_card"]) > len(p_2["win_card"]):
        return (p_1["name"],len(p_1["win_card"]))
    if len(p_2["win_card"]) > len(p_1["win_card"]):
        return (p_2["name"],len(p_2["win_card"]))
    return (p_1["name"],p_2["name"],len(p_1["win_card"]),len(p_2["win_card"]))
