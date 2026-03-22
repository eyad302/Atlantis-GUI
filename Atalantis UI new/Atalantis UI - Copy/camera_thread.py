import cv2
import time
from PySide6.QtCore import QThread, Signal
from PySide6.QtGui import QImage


class CameraThread(QThread):
    frame_ready = Signal(QImage)
    stream_lost = Signal()

    def __init__(self, gst_pipeline):
        super().__init__()
        self.gst_pipeline = gst_pipeline
        self.cap = None

    def run(self):
        self.cap = cv2.VideoCapture(self.gst_pipeline, cv2.CAP_GSTREAMER)

        if not self.cap.isOpened():
            print("Camera failed to open")
            self.stream_lost.emit()
            return

        last_frame_time = time.time()

        while not self.isInterruptionRequested():
            ret, frame = self.cap.read()

            if ret:
                last_frame_time = time.time()

                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                h, w, ch = rgb.shape
                img = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888).copy()

                self.frame_ready.emit(img)

            else:
                # if no frame for 2 seconds → stream lost
                if time.time() - last_frame_time > 2:
                    print("Stream lost")
                    self.stream_lost.emit()
                    break

                self.msleep(10)

        if self.cap:
            self.cap.release()

    def stop(self):
        self.requestInterruption()