# myvenv\scripts\python main.py
from openFract import runPyGame
def main():
    iterations = 200
    while True:
        print(f"Please enter wanted resolution:\n[1]Low\n[2]Medium\n[3]High\nPlease note higher resolution is more resource intensive and may cause lag")
        inpt = input()
        if inpt == '1':
            iterations = 200
            break
        elif inpt == '2':
            iterations = 600
            break
        elif inpt == '3':
            iterations = 1500
            break
    runPyGame(iterations)

if __name__ == "__main__":
    main()
    