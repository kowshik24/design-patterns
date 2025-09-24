from threading import Thread, Lock
import time

class Signglton(type):
    _instances = {}
    _lock = Lock()

    def __call__(self, *args, **kwargs):
        with self._lock:
            if self not in self._instances:
                instance = super().__call__(*args, **kwargs)
                time.sleep(1)
                self._instances[self] = instance
            return self._instances[self]

class NetworkDriver(metaclass=Signglton):
    def log(self):
        print(f"{self}\n")


def create_singleton():
    single = NetworkDriver()
    single.log()
    return single

if __name__ == "__main__":
    # a = create_singleton()
    # b = create_singleton()

    # Multi thread
    p1 = Thread(target=create_singleton)
    p2 = Thread(target=create_singleton)
    p1.start()
    p2.start()



