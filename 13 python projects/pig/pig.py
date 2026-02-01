import random
print("welcone to our game ")

def roll():
    min_value = 0 
    max_value = 6 
    roll = random.randint(min_value, max_value)
    return roll

while True: 
    players = input("Enter number of players betweeen(2-4)")
    if players.isdigit():
        players = int(players)
        if 2<= players <= 4:
            break
        else:
            print("Players must be 2-4!  ")
    else: 
        print("Ivalid input!")
        continue

max_score = 50
player_scores = [0 for _ in range(players)]
while max(player_scores)<max_score:
    for player_idx in range(players):
        print("player number ",player_idx + 1 , " turned has stared !")
        print("your total score is ", player_scores[player_idx])
        current_score = 0 

        while True:
            should_roll = input("would you like to roll ? press(r)").strip().lower()
            if should_roll != "r":
                break
            value = roll()
            if value ==1:
                print("you rolled 1 !, Turned down ")
                current_score = 0
                break
            else :
                current_score += value
                print("you rolled a:", value)
        player_scores[player_idx] += current_score
        print("Your total score is:", player_scores[player_idx])

max_score = max(player_scores)
winning_idx = player_scores.index(max_score)
print("Player number", winning_idx + 1,
      "is the winner with a score of:", max_score)
