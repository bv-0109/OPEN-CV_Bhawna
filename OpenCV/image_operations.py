import cv2
import numpy as np
import os

# Read Image
def read_image(path):
    image = cv2.imread(path)

    if image is None:
        print("Error: Could not load image.")
        return None

    return image


# Display Image
def display_image(window_name, image):
    cv2.imshow(window_name, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Save Image
def save_image(path, image):
    cv2.imwrite(path, image)


# Resize Image
def resize_image(image, width=600, height=400):
    return cv2.resize(image, (width, height))


# Flip Image
def flip_image(image):
    horizontal = cv2.flip(image, 1)
    vertical = cv2.flip(image, 0)
    both = cv2.flip(image, -1)

    return horizontal, vertical, both


# Draw Shapes and Text
def draw_shapes(image):

    output = image.copy()

    height, width = output.shape[:2]

    # Line
    cv2.line(output, (20, 20), (300, 20), (255, 0, 0), 3)

    # Rectangle
    cv2.rectangle(output, (50, 50), (250, 180), (0, 255, 0), 2)

    # Circle
    cv2.circle(output, (400, 120), 60, (0, 0, 255), 3)

    # Polygon
    points = np.array([
        [350, 250],
        [450, 300],
        [420, 380],
        [300, 360]
    ], np.int32)

    cv2.polylines(output, [points], True, (255, 255, 0), 3)

    # Text
    cv2.putText(
        output,
        "OpenCV Mini Project",
        (30, height - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    return output


# Translation
def translate_image(image, x=100, y=50):

    rows, cols = image.shape[:2]

    matrix = np.float32([
        [1, 0, x],
        [0, 1, y]
    ])

    return cv2.warpAffine(image, matrix, (cols, rows))


# Rotation
def rotate_image(image, angle=45):

    rows, cols = image.shape[:2]

    matrix = cv2.getRotationMatrix2D(
        (cols / 2, rows / 2),
        angle,
        1
    )

    return cv2.warpAffine(image, matrix, (cols, rows))


# Binary Threshold
def binary_threshold(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, threshold = cv2.threshold(
        gray,
        127,
        255,
        cv2.THRESH_BINARY
    )

    return threshold


# Gaussian Blur
def gaussian_blur(image):

    return cv2.GaussianBlur(image, (9, 9), 0)


# Median Blur
def median_blur(image):

    return cv2.medianBlur(image, 5)


# Morphological Operations
def morphology(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    kernel = np.ones((9, 9), np.uint8)

    top_hat = cv2.morphologyEx(
        gray,
        cv2.MORPH_TOPHAT,
        kernel
    )

    black_hat = cv2.morphologyEx(
        gray,
        cv2.MORPH_BLACKHAT,
        kernel
    )

    return top_hat, black_hat


# Edge Detection
def canny_edge(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return cv2.Canny(gray, 100, 200)