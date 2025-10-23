import random

def bananabid(my_player_number, my_bananas, monkey_position, opponent_bananas, past_bid_list, turn_number):

    if my_player_number == 1:
        
        if monkey_position == 0:
            return min(1, my_bananas)

        if monkey_position == 1:
            return min(10, my_bananas)
        
        if monkey_position == 2:
            return my_bananas
        
        if monkey_position == -1:
            return min(15, my_bananas)
        
        if monkey_position == -2:
            return max(50, my_bananas)
       
    else:

        if monkey_position == 0:
            return min(1, my_bananas)

        if monkey_position == -1:
            return min(10, my_bananas)
        
        if monkey_position == -2:
            return my_bananas
        
        if monkey_position == 1:
            return min(15, my_bananas)
        
        if monkey_position == 2:
            return max(50, my_bananas)

    if my_bananas <= 0:
        return 0
    
   
    