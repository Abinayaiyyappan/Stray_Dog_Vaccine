import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Load saved dog features (old)
known = np.load("known_dog.npy")

# Load new dog features
new = np.load("new_dog.npy")

# Compare
similarity = cosine_similarity(new, known)

print("Similarity Score:", similarity[0][0])

if similarity[0][0] > 0.85:
    print("✅ Same Dog")
else:
    print("🆕 New Dog")
