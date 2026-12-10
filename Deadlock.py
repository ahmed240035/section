import threading
import time

resource_1 = threading.Lock()
resource_2 = threading.Lock()

both_locked = threading.Barrier(2)


def thread_1():
    with resource_1:
        print("thread 1 acquire res 1")
        both_locked.wait()

        print("thread 1 waiting for res 2")

        with resource_2:
            print("thread 1 acquire res 2 complete")


def thread_2():
    with resource_2:
        print("thread 2 acquire res 2")
        both_locked.wait()

        print("thread 2 waiting for res 1")

        with resource_1:
            print("thread 2 acquire res 1 complete")


a = threading.Thread(target=thread_1, daemon=True)
b = threading.Thread(target=thread_2, daemon=True)

a.start()
b.start()
