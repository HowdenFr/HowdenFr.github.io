# License Plate Recognition
**by _Chetna Dawda and Frank Howden_**

**Project description**: This project was created as a college project to identify possible license plate regions in a vehicle image. The program applies Gaussian blurring, custom Canny edge detection, contour detection, rectangle filtering, and image cropping to find regions that may contain a license plate. It is also set up to use OpenCV and pytesseract for license plate detection and OCR-related processing.

---

## 🧑‍💻 Libraries used
The project was completed in Python.

🐍 Coding Language: **Python**  
📚 Libraries: PIL, NumPy, OpenCV, pytesseract

---

## 🚗 Test Images
The following images in this folder can be used to test the program:

- [`florida car.jpg`](florida%20car.jpg)
- [`hyundia.jpg`](hyundia.jpg)

The program currently loads `hyundia.jpg` by default. You can change the image filename in `license.py` to test `florida car.jpg` or another JPG image.

---

## 🖼️ Features of the Project

- Converts the source image to grayscale.
- Applies Gaussian blur to reduce image noise.
- Uses a custom Canny edge detection implementation.
- Finds contours and possible rectangular regions.
- Filters candidate regions based on size and rectangular aspect ratio.
- Crops and displays possible license plate regions.
- Includes pytesseract support for optional OCR processing.

---

## 📁 Project Structure

```text
License Recognition Folder/
├── license.py          # Main license plate detection program
├── canny_2.py          # Custom Canny edge detection implementation
├── convolve.py         # Image convolution and Gaussian blur functions
├── pixel.py            # Pixel gradient and edge data
├── florida car.jpg     # Test image
├── hyundia.jpg         # Default test image
└── README.md           # Project documentation
```

---

## ▶️ How to Run

1. Install Python and the required libraries:

   ```bash
   pip install pillow numpy opencv-python pytesseract
   ```

2. Move into the project folder:

   ```bash
   cd "License Recognition Folder"
   ```

3. Run the program:

   ```bash
   python license.py
   ```

The program will open the Canny edge image and any detected candidate regions. Make sure the test image and `license.py` are in the same folder.
