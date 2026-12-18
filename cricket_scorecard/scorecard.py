#cricket scorecard
BALLS_PER_OVER = 6

while True:
    total_overs = input("Match overs: ")
    if total_overs.isdigit() and int(total_overs) > 0:
        break

    print("Enter a valid number") 

total_overs = int(total_overs)
max_balls = total_overs * BALLS_PER_OVER
valid_options = ["0" ,"1" ,"2" ,"3" ,"4" ,"6" ,"w"]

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

def play_innings(team_name , target=None):

    print(f"==={team_name} batting===")
            
    runs = 0
    balls = 0
    wickets = 0
    current = 0

    batters = [
        {"name" : "Ali", "runs" : 0, "balls" : 0, "out" : False},
        {"name" : "Hamza", "runs" : 0, "balls" : 0, "out" : False},
        {"name" : "Usman", "runs" : 0, "balls" : 0, "out" : False}
    ]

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
            status ="Not Out"

        sr = strikerate(batter["runs"] , batter["balls"])    

        print(f"{batter['name']}: {batter['runs']} ({batter['balls']}) {status}  SR {sr}")            
        
    print(f"Total: {runs}/{wickets} ({overs(balls)})")
    print(f"Strike rate : {strikerate(runs, balls)}")

    return runs

first = play_innings("Team A")
second = play_innings("Team B" , first)

print("----MATCH RESULTS----")

if second > first:
    print("Team B won")

elif first > second:
    print(f"Team A won by {first - second} runs")

else:
    print("Match tied")    
    