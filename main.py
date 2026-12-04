from datetime import datetime
from pathlib import Path

import cv2 as cv
import os

def process_sign(frame):
    if frame is None:
        return
    try:
        dt = datetime.now()
        if not Path(f"{os.getcwd()}/captures").exists():
            os.mkdir(f"{os.getcwd()}/captures")
        cv.imwrite(f"{os.getcwd()}/captures/img-{dt.strftime("%H_%M_%S-%d_%m_%Y")}.png", frame)
    except Exception as e:
        print(e)
    else:
        print("sign_captured")

def main():
    _latest_frame = None
    cap = cv.VideoCapture(0)
    cv.namedWindow('EthSL Capture')
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        _latest_frame = frame
        cv.imshow('EthSL Capture', frame)
        key = cv.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('p'):
            process_sign(_latest_frame)
    cap.release()
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()
