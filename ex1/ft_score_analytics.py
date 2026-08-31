from sys import argv

print("\n=== Player Score Analytics ===\n")
arguments = argv[1:]
scores = []
invalid_params = []


for arg in arguments:
    try:
        sc = int(arg)
        if sc < 0:
            invalid_params.append(arg)
            continue
        scores.append(sc)

    except ValueError:
        invalid_params.append(arg)

for invalid in invalid_params:
    print(f">>> Invalid parameter: '{invalid}'\n")

if len(scores) == 0:
    print("No scores provided. Usage: python3 ft_score_analytics.py "
          "<score1> <score2> ...")
else:
    print(f"--> Scores processed: {scores}")
    print(f"--> Total players: => {len(scores)} <=")
    print(f"--> Total scores: => {sum(scores)} <=")
    print(f"--> Average score: => {round(sum(scores) / len(scores), 1)} <=")
    print(f"--> High score: => {max(scores)} <=")
    print(f"--> Low score: => {min(scores)} <=")
    print(f"--> Score range: => {max(scores) - min(scores)} <=")
