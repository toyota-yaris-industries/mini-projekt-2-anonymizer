#!/usr/bin/python3
import cv2
import numpy as np

from camera import Camera
from draw import draw_line
from eye_detector import detect

if __name__ == "__main__":
    print(cv2.__version__)
    print(np.__version__)
    with Camera(0) as cam:
        while True:
            frame = cam.get_frame()

            if frame is None:
                continue

            faces = detect(frame)
            draw_line(frame, faces)
            cv2.imshow("Oczy", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

cv2.destroyAllWindows()
