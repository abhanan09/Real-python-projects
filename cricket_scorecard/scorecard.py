#cricket scorecard
import random

BALLS_PER_OVER = 6
valid_options = ["0", "1", "2", "3", "4", "6", "w"]


def get_batters(team_name , player_count):
    batters = []
    print(f"\nEnter batters for {team_name}:")

    for i in range(player_count):
        name = input(f"Batter {i + 1}: ").strip()
        if not name:
            name = f"Player {i + 1}"

        batters.append({"name": name, "runs": 0, "balls": 0, "out": False})
    return batters


def overs(balls):
    overs_completed = balls // BALLS_PER_OVER
    balls_remaining = balls % BALLS_PER_OVER

    overs_and_balls = f"{overs_completed}.{balls_remaining}"

    return overs_and_balls


def strikerate(runs, balls):
    if balls == 0:
        return 0
    strike_rate = runs / balls * 100
    return round(strike_rate, 2)


def play_innings(team_name, batters, max_balls, target=None):

    print(f"==={team_name} batting===")

    runs = 0
    balls = 0
    wickets = 0
    current = 0

    while True:
        result = input("ball result (0,1,2,3,4,6,w) or 'end': ").lower()

        if result == "end":
            break

        if result in valid_options:

            if result == "w":
                batters[current]["out"] = True
                print("OUT")
                wickets += 1
                balls += 1
                batters[current]["balls"] += 1
                current += 1

            else:
                result_int = int(result)
                runs += result_int
                balls += 1
                batters[current]["runs"] += result_int
                batters[current]["balls"] += 1

            if balls >= max_balls:
                print("Innings completed!")
                break

            if wickets == len(batters) - 1:
                print("ALL OUT. Innings has ended")
                break

            if target is not None and runs > target:
                print("Target chased!")
                break
        else:
            print("Invalid value")

    print("\n---SCORECARD---")

    for batter in batters:
        if batter["out"] == True:
            status = "Out"
        else:
            status = "Not Out"

        sr = strikerate(batter["runs"], batter["balls"])

        print(f"{batter['name']}: {batter['runs']} ({batter['balls']}) {status}  SR {sr}")

    print(f"Total: {runs}/{wickets} ({overs(balls)})")
    print(f"Strike rate : {strikerate(runs, balls)}")

    return runs


def play_match():
    # ---------- MATCH SETUP ----------

    while True:
        total_overs = input("Match overs: ")
        if total_overs.isdigit() and int(total_overs) > 0:
            break
        print("Enter a valid number")

    total_overs = int(total_overs)
    max_balls = total_overs * BALLS_PER_OVER

    while True:
        player_count = input("Players per team: ")
        if player_count.isdigit() and int(player_count) >= 2:
            break
        print("Enter a whole number, at least 2")

    player_count = int(player_count)

    while True:
        team_1 = input("Team 1 name: ").strip()
        if team_1:
            break
        print("Name can't be empty")

    while True:
        team_2 = input("Team 2 name: ").strip()
        if team_2 and team_2.lower() != team_1.lower():
            break
        print("Name can't be empty or the same as Team 1")

    team_1_batters = get_batters(team_1 , player_count)
    team_2_batters = get_batters(team_2 , player_count)

    # ---------- TOSS ----------

    print("\n---TOSS---")
    while True:
        call = input(f"{team_1}, call it (heads/tails): ").lower()
        if call in ["heads", "tails"]:
            break
        print("Type heads or tails")

    flip = random.choice(["heads", "tails"])
    print(f"Coin landed on {flip}")

    if call == flip:
        toss_winner = team_1
        toss_loser = team_2
    else:
        toss_winner = team_2
        toss_loser = team_1

    print(f"{toss_winner} has won the toss")

    while True:
        decision = input(f"{toss_winner}, choose bat or bowl: ").lower()
        if decision in ["bat", "bowl"]:
            break
        print("Type bat or bowl")

    if decision == "bat":
        batting_first = toss_winner
        batting_second = toss_loser
    else:
        batting_first = toss_loser
        batting_second = toss_winner

    if batting_first == team_1:
        first_batters = team_1_batters
        second_batters = team_2_batters
    else:
        first_batters = team_2_batters
        second_batters = team_1_batters

    # ---------- MATCH ----------

    first = play_innings(batting_first, first_batters, max_balls)
    second = play_innings(batting_second, second_batters, max_balls, target=first)

    print("\n----MATCH RESULTS----")

    if second > first:
        print(f"{batting_second} won")
    elif first > second:
        print(f"{batting_first} won by {first - second} runs")
    else:
        print("Match tied")


while True:
    print("\n=== CRICKET SCORECARD ===")
    print("1. Start match")
    print("2. Exit")

    choice = input("Choose: ").strip()

    if choice == "1":
        play_match()

    elif choice == "2":
        print("Goodbye!")
        break
    else:
        print("Type 1 or 2")