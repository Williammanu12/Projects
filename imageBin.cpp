#include <iostream>
#include <string>
#include "bitmap_image.hpp"

int main(int argc, char* argv[]) {
    if (argc < 3) {
        std::cerr << "Usage: ./program input.bmp output.bmp\n";
        return 1;
    }

    std::string inputFile = argv[1];
    std::string outputFile = argv[2];

    bitmap_image image(inputFile);
    image.convert_to_grayscale();

    unsigned int width = image.width();
    unsigned int height = image.height();

    unsigned long total = 0;
    unsigned char red, green, blue;

    for (unsigned int row = 0; row < height; ++row) {
        for (unsigned int col = 0; col < width; ++col) {
            image.get_pixel(col, row, red, green, blue);
            total += red;
        }
    }

    unsigned int numPixels = width * height;
    unsigned int threshold = total / numPixels;

    for (unsigned int row = 0; row < height; ++row) {
        for (unsigned int col = 0; col < width; ++col) {
            image.get_pixel(col, row, red, green, blue);
            if (red < threshold) {
                image.set_pixel(col, row, 0, 0, 0);
            } else {
                image.set_pixel(col, row, 255, 255, 255);
            }
        }
    }

    image.save_image(outputFile);

    return 0;
}
