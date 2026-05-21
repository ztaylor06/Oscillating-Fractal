# myvenv\scripts\python main.py

# cool coordinate
# X: -0.6793311884918459 Y: 0.05706223791536069

from openFract import videoMode
from openFract import controlMode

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

    CoV = input(f"Control mode or Video mode? \n[1] Control\n[2] Video\n")

    if CoV == '1':
        controlMode(iterations)
    if CoV == '2':
        seconds = int(input("How long should the video be in seconds? "))
        xCord = input("What X coordinate? ")
        yCord = input("What Y coordinate? ")
        print("Generating.....")
        videoMode(iterations, seconds, xCord, yCord)

if __name__ == "__main__":
    main()
    