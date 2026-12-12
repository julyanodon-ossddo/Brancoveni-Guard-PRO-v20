import cv2, time, os
from datetime import datetime

SAVE_DIR = os.path.expanduser("~/Birou/truck_adas/inregistrari")
os.makedirs(SAVE_DIR, exist_ok=True)

def record_all():
    caps = {i: cv2.VideoCapture(i) for i in range(4)}
    caps = {i: c for i, c in caps.items() if c.isOpened()}
    if not caps:
        print("[EROARE] Nicio camera video detectata.")
        return
    print(f"[REC] Inregistrare pornita pe camerele: {list(caps.keys())}")
    try:
        while True:
            ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            writers = {}
            for i, c in caps.items():
                w = int(c.get(cv2.CAP_PROP_FRAME_WIDTH) or 1280)
                h = int(c.get(cv2.CAP_PROP_FRAME_HEIGHT) or 720)
                writers[i] = cv2.VideoWriter(os.path.join(SAVE_DIR, f"CAM{i}_{ts}.mp4"), cv2.VideoWriter_fourcc(*"mp4v"), 20.0, (w, h))
            start = time.time()
            while (time.time() - start) < 300:
                for i, c in caps.items():
                    ret, frame = c.read()
                    if ret:
                        cv2.putText(frame, f"BRANCOVENI PRO CAM{i} | {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
                        writers[i].write(frame)
            for wr in writers.values():
                wr.release()
    finally:
        for c in caps.values():
            c.release()

if __name__ == "__main__":
    record_all()
