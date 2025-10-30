# volume_async.py
import threading, time, subprocess

class AsyncVolumeSetter:
    def __init__(self, max_hz=10, change_thresh=2):
        self.interval = 1.0 / max_hz
        self.change_thresh = float(change_thresh)
        self._target = None
        self._last_sent = None
        self._last_time = 0.0
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._t = threading.Thread(target=self._worker, daemon=True)
        self._t.start()

    def set(self, vol_percent: float):
        # clamp 0..100 and store only the latest request
        v = int(max(0, min(100, round(float(vol_percent)))))
        with self._lock:
            self._target = v

    def stop(self):
        self._stop.set()
        self._t.join(timeout=1)

    def _worker(self):
        while not self._stop.is_set():
            now = time.time()
            with self._lock:
                tgt = self._target

            should_send = False
            if tgt is not None:
                if self._last_sent is None:
                    should_send = True
                else:
                    # only send if changed enough AND not too frequently
                    if abs(tgt - self._last_sent) >= self.change_thresh and (now - self._last_time) >= self.interval:
                        should_send = True

            if should_send:
                try:
                    subprocess.Popen(
                        ["osascript", "-e", f"set volume output volume {tgt}"],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
                    )
                    self._last_sent = tgt
                    self._last_time = now
                except Exception:
                    pass  # ignore transient failures

            # sleep a bit; wake up frequently to stay responsive
            self._stop.wait(0.01)
