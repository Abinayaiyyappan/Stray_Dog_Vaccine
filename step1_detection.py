from ultralytics import YOLO
import cv2
import os

print(os.getcwd())

model = YOLO("yolov8n.pt")

img = cv2.imread("input.jpg")

if img is None:
    print("❌ Image not loaded. Check file name or path.")
    exit()

results = model(img)

for r in results:
    for box in r.boxes:
        cls = int(box.cls[0])
        if model.names[cls] == "dog":
            x1,y1,x2,y2 = map(int, box.xyxy[0])
            cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,0),2)

cv2.imshow("Dog Detected", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

