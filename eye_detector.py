from typing import Sequence

import cv2
from cv2.typing import MatLike, Rect
import numpy as np

FACE_CASCADE = cv2.CascadeClassifier("cascades/haarcascade_frontalface_default.xml")
EYE_CASCADE = cv2.CascadeClassifier("cascades/haarcascade_eye_tree_eyeglasses.xml")

if FACE_CASCADE.empty() or EYE_CASCADE.empty():
                raise FileNotFoundError("Sprawdź ścieżki do plików .xml w folderze cascades/")



def detect(img: MatLike) -> list[list[Rect]]:
    """Detects eyes on faces visible in given image

    Args:
        img: Source image in OpenCV format.

    Returns:
        List of faces that contains a list of eye positions in x, y, w, h order. They appear in global image coordinates
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = FACE_CASCADE.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
    )

    eyes_on_faces = list()
    for x, y, w, h in faces:
        roi_h = int(h * 0.6)
        roi_gray = gray[y : y + roi_h, x : x + w]
        roi_color = img[y : y + roi_h, x : x + w]
        
        # detect eyes using cascades
        local_eyes = EYE_CASCADE.detectMultiScale(roi_gray, scaleFactor=1.08, minNeighbors=8, minSize=(18, 18))
        local_eyes = list(local_eyes)
        # change the eye coordinates to image range instead of ROI range
        for idx in range(len(local_eyes)):
            local_eyes[idx][0] += x
            local_eyes[idx][1] += y

        eyes_on_faces.append(local_eyes)

    return eyes_on_faces
