import shutil

if __name__ == "__main__":
    day = 9
    path = shutil.copyfile("template.py", f"day{day}.py")
    with open(f"inputs/day{day}.txt", "x") as f:
        pass

    with open(f"inputs/example{day}.txt", "x") as f:
            pass