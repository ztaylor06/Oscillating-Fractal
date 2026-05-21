import pygame
import shutil
import os
import platform
import subprocess
from subprocess import Popen, PIPE, check_output

def runCpp(moveX, moveY, zoom, iterations):
    # Create a.exe (Windows implementation)
    process = Popen(f'a.exe {moveX} {moveY} {zoom} {iterations}', shell=True, stdout=PIPE, stderr=PIPE)
    stdout, stderr = process.communicate()  # waits for process to finish

    if process.returncode != 0: # check for no errors
        print(f"There is an error in C++, Exit Code:  {stderr.decode()}")

    return process.returncode

def videoMode(iterations, seconds, initialX, initialY):
    zoom = .005
    
    subprocess.check_output(
    "g++ -std=c++17 -O3 -march=native -ffast-math Fractal.cpp -lpthread",
    stdin=None,
    stderr=subprocess.STDOUT,
    shell=True
    )
    
    for frame in range(seconds * 30):
        if runCpp(initialX, initialY, zoom, iterations) == 0:
            zoom /= 1.05

            frame_file_path = os.path.join(rf'Images\Frame{frame}.ppm')
            shutil.copy("mandelbrotOutput.ppm", frame_file_path)

            print(f"Frame {frame} generated.")

    # make video from frames
    subprocess.run([
        "ffmpeg", "-framerate", "30",
        "-i", r"Images\Frame%d.ppm",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "output.mp4"
    ])

    

def controlMode(iterations):
    pygame.init()
    print("Welcome to MandelBrot! Use arrow Keys to move, 'Z' to zoom in and 'X' to zoom out.")
    print(f"Displaying with {iterations} maximum iterations.")

    subprocess.check_output(
    "g++ -std=c++17 -O3 -march=native -ffast-math Fractal.cpp -lpthread",
    stdin=None,
    stderr=subprocess.STDOUT,
    shell=True
    )
    screen = pygame.display.set_mode((1000, 1000))
    # Define the path to your PPM file

    moveX = 0.0
    moveY = 0.0
    moveDis = 150
    zoom = 0.005
    newFrame = False
    running = True

    runCpp(moveX, moveY, zoom, iterations)
    ppm_file_path = os.path.join('mandelbrotOutput.ppm')
    # Load the PPM image into a Surface object
    try:
        #load image from ppm
        mandelbrot_image = pygame.image.load(ppm_file_path).convert()
        screen.blit(mandelbrot_image, (0, 0))
        #converts to pygame.surface object
    except pygame.error as e: 
        print(f"Error loading image: {e}")
        
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                print(f"X: {moveX} Y: {moveY}")
                if event.key == pygame.K_z:
                    initialZoom = zoom
                    zoom = (zoom / 1.25)
                    newFrame = True
                if event.key == pygame.K_x:
                    initialZoom = zoom
                    zoom = (zoom * 1.25)
                    newFrame = True
                if event.key == pygame.K_RIGHT:
                    #print("Right arrow key pressed")
                    moveX += moveDis * (zoom / 2)
                    newFrame = True
                if event.key == pygame.K_LEFT:
                    #print("Left arrow key pressed")
                    moveX += -moveDis * (zoom / 2)
                    newFrame = True
                if event.key == pygame.K_UP:
                    #print("UP arrow key pressed")
                    moveY += moveDis * (zoom / 2)
                    newFrame = True
                if event.key == pygame.K_DOWN:
                    #print("DOWN arrow key pressed")
                    moveY += -moveDis * (zoom / 2)
                    newFrame = True
        if newFrame:
            #python will wait for Fractal.cpp to return 0, ensuring no errors, and then load the image
            if (runCpp(moveX, moveY, zoom, iterations) == 0):
                try:
                    mandelbrot_image = pygame.image.load(ppm_file_path).convert()
                except FileNotFoundError:
                    pass
                newFrame = False
                screen.blit(mandelbrot_image, (0, 0))
        pygame.display.flip()
    pygame.quit()
    os.remove("a.exe")



