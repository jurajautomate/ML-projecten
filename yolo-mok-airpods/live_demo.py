# Live demo: mijn getrainde YOLO (ronde 3) op de webcam.
# Starten vanuit de hoofdmap van deze repo, stoppen met q.
import cv2
import time
from ultralytics import YOLO

CAMERA = 0   # 0 = iPhone (Continuity Camera), 1 = MacBook-camera
DEVICE = "mps"   # "mps" = GPU van een Mac met Apple-chip, "cpu" werkt overal, "0" = NVIDIA-GPU

# best.pt van ronde 3 (train-4), het model dat ik op de validatieset koos
model = YOLO("runs/detect/train-4/weights/best.pt")

cam = cv2.VideoCapture(CAMERA)
time.sleep(1.5)   # camera eerst laten opwarmen, anders is het eerste beeld leeg (macOS)

while True:
    ok, beeld = cam.read()
    if not ok:
        continue

    resultaat = model.predict(beeld, conf=0.5, device=DEVICE, verbose=False)[0]
    cv2.imshow("Mok en AirPods - live (q = stoppen)", resultaat.plot())

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
