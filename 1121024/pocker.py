player_choice ='Y'
pc_choice ='Y'

player_first_card = input('player: ')
pc_first_card = input('computer: ')
player_choice = input('choose1: ')


def card_trans(card):
    card_point = {'A':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':0.5,'Q':0.5,'K':0.5}
    return card_point.get(card)

player_point = 0
pc_point = 0

player_point = card_trans(player_first_card)
pc_point = card_trans(pc_first_card)
print('pp: %.1f'%player_point)
print('pc: %.1f'%pc_point)

while(player_choice=='Y' or pc_choice=='Y'):
    if(player_choice=='Y'):
        player_point1 = input('player: ')
        player_point = player_point + card_trans(player_point1)
        print('pp: %.1f'%player_point)
    if(player_point>10.5):
        player_point = 0
        break
    if(pc_choice=='Y'):
        pc_point1 = input('computer: ')
        pc_point = pc_point+card_trans(pc_point1)
        print('pc: %.1f'%pc_point)
    if(pc_point>10.5):
        pc_point = 0
        break
    if(player_choice=='Y'):
        player_choice = input('choose2: ')

    if(pc_point>=player_point and pc_point>8):
        print('00')
        pc_choice='N'

if(pc_point > player_point): 
    print("computer win")
elif(pc_point < player_point): 
    print("player win")
else: 
    print("it's a tie")