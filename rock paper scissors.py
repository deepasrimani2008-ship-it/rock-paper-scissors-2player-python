print("Rock Paper Scissors Game (2 Players) ")
score1 = 0
score2 = 0

for i in range(3):
    print("User 1, enter your choice (rock/paper/scissors): ")
    user1 = input().lower()
    print("User 2, enter your choice (rock/paper/scissors): ")
    user2 = input().lower()
    if user1 == user2:
        print("It's a Tie!")
    elif (user1 == "rock" and user2 == "scissors") or (user1 == "paper" and user2 == "rock") or (user1 == "scissors" and user2 == "paper"):
        print("User 1 Wins this round")
        score1 = 10
    else:
        print("User 2 Wins this round")
        score2 = 10

print("\nFinal Scores:")
print("User 1:", score1)
print("User 2:", score2)
