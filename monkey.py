# monkey_banana.py
def solve_monkey_banana():
    print("Initial State: Monkey at door, Box at window, Banana at middle.")
    steps = [
        "1. Monkey walks from door to window.",
        "2. Monkey pushes box from window to middle.",
        "3. Monkey climbs onto the box.",
        "4. Monkey grasps the banana."
    ]
    for step in steps:
        print(step)
    print("Goal State: Monkey has banana!")

if __name__ == "__main__":
    solve_monkey_banana()