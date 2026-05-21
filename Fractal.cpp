#include <iostream>
#include <fstream>
#include <complex>
#include <thread>
#include <string>
#include <cstdio>
#include "combine.cpp"

using namespace std;

// Original mandelBrot
void setColor(int r, int g, int b, FILE *f);

void drawMandelBrot(double panX,double panY, double zoom, int wanted_width, int wanted_height,int startX, int startY, int opFile , int iter);

int main(int argc, char* argv[])
{
    double panX = std::stod(argv[1]);
    double panY = std::stod(argv[2]);
    double zoom = std::stod(argv[3]);
    int iterations = std::stod(argv[4]);


    //1 = TOPLEFT; 2 = TOPRIGHT; 3 = BOTLEFT; 4 = BOTRIGHT
    thread tOne(drawMandelBrot, panX, panY,zoom,500,500,0,0,1, iterations);
    thread tTwo(drawMandelBrot,panX,panY,zoom,500,500,500,0,2, iterations);
    thread tThree(drawMandelBrot,panX,panY,zoom,500,500,0,500,3, iterations);
    thread tFour(drawMandelBrot,panX,panY,zoom,500,500,500,500,4, iterations);
    tOne.join();
    tTwo.join();
    tThree.join();
    tFour.join();

    combinePPM("Threads/Thread1.ppm", "Threads/Thread2.ppm","Threads/Thread3.ppm", "Threads/Thread4.ppm");

    return 0;
}

void drawMandelBrot(double panX,double panY, double zoom, int wanted_width, int wanted_height, int startX, int startY, int opFile, int iter) {
    const int maxIterations{iter}; 
    int width = {1000};
    int height = {1000};
    int iterations = {0};

    string fStr  = "Threads/Thread" + to_string(opFile) + ".ppm";
    const char* file = fStr.c_str();
  
    FILE *f = fopen(file, "wb");
    fprintf(f, "P6\n");
    fprintf(f, "%d %d\n", wanted_width, wanted_height);
    fprintf(f, "255\n");
    int x_offset = startX + wanted_width;
    int y_offset = startY + wanted_height;
    for (int y = startY ; y < y_offset; y++)
    {
        for (int x = startX; x < x_offset; x++)
        {
            iterations = 0;

            double originX = -.075;
            double originY = 0.0;
            double cX = originX + panX + (x - width / 2.0) * zoom; // Coordinate * Zoom
            double cY = originY + panY - (y - height / 2.0) * zoom;

            double zX = 0.0;
            double zY = 0.0;

            // While the result of our complex equation z is less than 4, therefore still a stable number in the madelbrot set
            while ((zX * zX + zY * zY) <= 4 && iterations < maxIterations)
            {
                double temp = zX * zX - zY * zY + cX;
                zY = 2*zX*zY + cY;
                zX = temp;

                // Burning Ship Fractal
                // double temp = zX * zX - zY * zY + cX;
                // zY = abs(2*zX*zY) + cY;
                // zX = temp;

                iterations += 1;
            }
            
            if (iterations < maxIterations && iterations > 0) {
                const int palette[16][3] = {
                    {66, 30, 15},  
                    {25, 7, 26},   
                    {9, 1, 47},    
                    {4, 4, 73},
                    {0, 7, 100},   
                    {12, 44, 138}, 
                    {24, 82, 177},  
                    {57, 125, 209},
                    {134, 181, 229},
                    {211, 236, 248},
                    {241, 233, 191},
                    {248, 201, 95},
                    {255, 170, 0}, 
                    {204, 128, 0}, 
                    {153, 87, 0},   
                    {106, 52, 3}
                    // {180, 210, 230},
                    // {160, 195, 220},
                    // {130, 170, 210},
                    // {90, 145, 200},
                    // {0, 7, 100},   
                    // {12, 44, 138}, 
                    // {24, 82, 177},  
                    // {57, 125, 209},
                    // {134, 181, 229},
                    // {211, 236, 248},
                    // {241, 233, 191},
                    // {180, 230, 160},
                    // {120, 200, 100},
                    // {60, 160, 60},
                    // {20, 110, 40},
                    // {5, 65, 20}
                };
                int i = iterations % 16;
                setColor(palette[i][0], palette[i][1], palette[i][2], f);
            }
            else setColor(0, 0, 0, f);
        }
    }
    fclose(f);
    cout << "finished writing" + to_string(opFile) << endl;
}

void setColor (int r, int g, int b, FILE *f) 
{
    fputc(r, f);
    fputc(g, f);
    fputc(b, f);
}

