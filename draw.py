import cv2
from cv2.typing import MatLike, Rect


def draw_line(frame: MatLike, faces: list[list[Rect]]):
    for face in faces:
        print(len(face))
        if len(face) == 0:
            continue
        elif len(face) == 1:
            ex, ey, ew, eh = face[0]
            _ = cv2.rectangle(frame, (ex, ey), (ex + ew, ey + eh), (0, 0, 0), -1)
        elif len(face) == 2:
            eye_1 = face[0]
            eye_2 = face[1]
            if eye_1[0] > eye_2[0]:
                eye_1, eye_2 = eye_2, eye_1
            _ = cv2.rectangle(
                frame,
                (eye_1[0], eye_1[1]),
                (eye_2[0] + eye_2[2], eye_2[1] + eye_2[3]),
                (0, 0, 0),
                -1,
            )
