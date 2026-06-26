import os
from image_operations import (
    read_image,
    display_image,
    save_image,
    resize_image,
    flip_image,
    draw_shapes,
    translate_image,
    rotate_image,
    binary_threshold,
    gaussian_blur,
    median_blur,
    morphology,
    canny_edge
)

from video_operations import (
    process_video,
    webcam_capture
)

# File paths
IMAGE_PATH = "input/sample.jpg"
VIDEO_PATH = "input/sample_video.mp4"
OUTPUT_FOLDER = "output"

# Create output folder if it doesn't exist
if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)


# ---------------- IMAGE PROCESSING ---------------- #
def process_image():

    image = read_image(IMAGE_PATH)

    if image is None:
        return

    # Original Image
    display_image("Original Image", image)

    # Resize
    resized = resize_image(image)
    display_image("Resized Image", resized)
    save_image(os.path.join(OUTPUT_FOLDER, "resized.jpg"), resized)

    # Flip
    horizontal, vertical, both = flip_image(image)

    display_image("Horizontal Flip", horizontal)
    display_image("Vertical Flip", vertical)
    display_image("Both Flip", both)

    save_image(os.path.join(OUTPUT_FOLDER, "horizontal_flip.jpg"), horizontal)
    save_image(os.path.join(OUTPUT_FOLDER, "vertical_flip.jpg"), vertical)
    save_image(os.path.join(OUTPUT_FOLDER, "both_flip.jpg"), both)

    # Draw Shapes & Text
    shapes = draw_shapes(image)
    display_image("Shapes and Text", shapes)
    save_image(os.path.join(OUTPUT_FOLDER, "shapes_text.jpg"), shapes)

    # Translation
    translated = translate_image(image)
    display_image("Translated Image", translated)
    save_image(os.path.join(OUTPUT_FOLDER, "translated.jpg"), translated)

    # Rotation
    rotated = rotate_image(image)
    display_image("Rotated Image", rotated)
    save_image(os.path.join(OUTPUT_FOLDER, "rotated.jpg"), rotated)

    # Threshold
    threshold = binary_threshold(image)
    display_image("Binary Threshold", threshold)
    save_image(os.path.join(OUTPUT_FOLDER, "threshold.jpg"), threshold)

    # Gaussian Blur
    gaussian = gaussian_blur(image)
    display_image("Gaussian Blur", gaussian)
    save_image(os.path.join(OUTPUT_FOLDER, "gaussian_blur.jpg"), gaussian)

    # Median Blur
    median = median_blur(image)
    display_image("Median Blur", median)
    save_image(os.path.join(OUTPUT_FOLDER, "median_blur.jpg"), median)

    # Morphology
    tophat, blackhat = morphology(image)

    display_image("TopHat", tophat)
    display_image("BlackHat", blackhat)

    save_image(os.path.join(OUTPUT_FOLDER, "tophat.jpg"), tophat)
    save_image(os.path.join(OUTPUT_FOLDER, "blackhat.jpg"), blackhat)

    # Canny Edge Detection
    edges = canny_edge(image)
    display_image("Canny Edge Detection", edges)
    save_image(os.path.join(OUTPUT_FOLDER, "canny.jpg"), edges)

    print("\n✅ Image processing completed successfully!")
    print("All processed images have been saved in the 'output' folder.")


# ---------------- MAIN MENU ---------------- #
while True:

    print("\n======================================")
    print(" OpenCV Image & Video Processing ")
    print("======================================")
    print("1. Image Processing")
    print("2. Video Processing")
    print("3. Webcam Capture")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        process_image()

    elif choice == "2":
        process_video(
            VIDEO_PATH,
            os.path.join(OUTPUT_FOLDER, "output_video.avi")
        )

    elif choice == "3":
        webcam_capture()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")