# OpenCV Image and Video Processing Mini Project

## Project Description

This mini project demonstrates various image and video processing techniques using the OpenCV library in Python. It performs multiple operations on images and videos, including transformations, filtering, edge detection, morphological operations, and webcam capture.

The project is developed as part of a Computer Vision/OpenCV practical assignment.

---

## Objectives

- Read, display, and save images
- Resize images
- Flip images horizontally, vertically, and both
- Draw shapes and add text on images
- Translate images using warpAffine
- Rotate images using getRotationMatrix2D
- Apply Binary Thresholding
- Apply Gaussian Blur and Median Blur
- Perform Morphological Operations (TopHat and BlackHat)
- Detect edges using the Canny Edge Detector
- Read and write video files
- Capture live video using a webcam

---

## Technologies Used

- Python 3.x
- OpenCV (cv2)
- NumPy

---

## Project Structure

```
OpenCV_Image_Video_Processing/
│
├── main.py
├── image_operations.py
├── video_operations.py
├── requirements.txt
├── README.md
│
├── input/
│   ├── sample.jpg
│   └── sample_video.mp4
│
└── output/
```

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

or

```bash
pip install opencv-python numpy
```

---

## How to Run

Open the project folder in Visual Studio Code.

Run:

```bash
python main.py
```

A menu will appear:

```
1. Image Processing
2. Video Processing
3. Webcam Capture
4. Exit
```

Choose the desired option to perform the corresponding operation.

---

## Output

The program will:

- Display original and processed images.
- Save processed images inside the **output** folder.
- Read and display video files.
- Save the processed video.
- Capture and display live webcam video.

---

## Image Processing Operations

- Read Image
- Display Image
- Save Image
- Resize Image
- Flip Image
- Draw Shapes
- Add Text
- Image Translation
- Image Rotation
- Binary Thresholding
- Gaussian Blur
- Median Blur
- Morphological Operations
- Canny Edge Detection

---

## Video Processing Operations

- Read Video File
- Write Video File
- Capture Live Webcam Video

---

## Expected Output

- Original image displayed.
- Resized image.
- Flipped images.
- Image with shapes and text.
- Translated image.
- Rotated image.
- Binary threshold image.
- Gaussian blurred image.
- Median blurred image.
- TopHat image.
- BlackHat image.
- Canny edge detected image.
- Original and processed videos.
- Live webcam feed.

All processed files are automatically saved in the **output** folder.

---
