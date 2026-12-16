# cricket scorecard - version 1 (one batter)

# constants
BALLS_PER_OVER = 6

# match setup
total_overs = 2
max_balls = total_overs * BALLS_PER_OVER
valid_options = ["0", "1", "2", "3", "4", "6"]
runs = 0
balls = 0


# functions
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


# main loop
while True:
    result = input("ball result (0,1,2,3,4,6) or 'end': ").lower()

    if result == "end":
        break

    if result in valid_options:
        result_int = int(result)
        runs += result_int
        balls += 1

        if balls >= max_balls:
            print("Innings completed!")
            break

    else:
        print("Invalid value")


# final printouts
print(f"Runs : {runs}")
print(f"Overs : {overs(balls)}")
print(f"Strike rate : {strikerate(runs, balls)}")