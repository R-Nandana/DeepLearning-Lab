
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# Read the input image
path = input("Enter image path: ")
color = cv2.imread(path)

if color is None:
    print("Error: Image not found!")
    exit()

# Convert colour image into grayscale
gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)

# Get translation distances
tx = int(input("Enter horizontal shift: "))
ty = int(input("Enter vertical shift: "))

def transform_image(img, mode):

    height, width = img.shape[:2]

    # Create output folder
    folder = os.path.join("Output", mode)
    os.makedirs(folder, exist_ok=True)

    images = {"Original": img}

    # 1. Scaling
    for scale in [0.5, 1.5, 2.0]:

        scaled = cv2.resize(
            img, None, fx=scale, fy=scale
        )

        images[f"Scaling {int(scale * 100)}%"] = scaled

    # 2. Translation
    translation_matrix = np.float32([
        [1, 0, tx],
        [0, 1, ty]
    ])

    translated = cv2.warpAffine(
        img, translation_matrix, (width, height)
    )

    images["Translation"] = translated

    # 3. Rotation
    center = (width / 2, height / 2)

    for angle in [45, 90, 180]:

        rotation_matrix = cv2.getRotationMatrix2D(
            center, angle, 1.0
        )

        rotated = cv2.warpAffine(
            img, rotation_matrix, (width, height)
        )

        images[f"Rotation {angle}"] = rotated

    # 4. Display and save images
    plt.figure(figsize=(14, 8))

    for i, (title, output) in enumerate(images.items()):

        plt.subplot(2, 4, i + 1)

        if mode == "Grayscale":
            plt.imshow(output, cmap="gray")
        else:
            plt.imshow(
                cv2.cvtColor(output, cv2.COLOR_BGR2RGB)
            )

        plt.title(title)
        plt.axis("off")

        # Save transformed images
        if title != "Original":
            filename = title.replace(" ", "_")
            cv2.imwrite(
                os.path.join(folder, filename + ".png"),
                output
            )

    plt.suptitle(
        mode + " Image Transformations",
        fontsize=18
    )

    plt.tight_layout()
    plt.show()


# Perform transformations on both images
transform_image(color, "Colour")
transform_image(gray, "Grayscale")

print("All transformed images saved successfully!")
