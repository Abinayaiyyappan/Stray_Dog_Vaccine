import cv2
import numpy as np
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
from tensorflow.keras.preprocessing.image import img_to_array

# Load CNN model
model = MobileNetV2(weights="imagenet", include_top=False, pooling="avg")

# Read dog image
img = cv2.imread("input.jpg")

# Resize (CNN standard size)
img = cv2.resize(img, (224, 224))

# Convert image to array
img = img_to_array(img)

# Preprocess
img = preprocess_input(img)

# Add batch dimension
img = np.expand_dims(img, axis=0)

# Extract features
features = model.predict(img)

print("Feature shape:", features.shape)

np.save("new_dog.npy", features)
print("New dog features saved")
if features is not None:
    np.save("new_dog.npy", features)
    print("New dog features saved")
else:
    print("Image not loaded!")
