#!/usr/bin/python3
import cv2
import numpy as np

from camera import Camera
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
            # iterate trough the faces and its eye positions
            for face in faces:
                for ex, ey, ew, eh in face:
                    cv2.rectangle(frame, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)

            cv2.imshow("Oczy", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

cv2.destroyAllWindows()
                
