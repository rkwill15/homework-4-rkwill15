import threading


class ReaderWriterLock:
    def __init__(self):
        """
        init for ReaderWriterLock Class
        Parameters
            self Description
        """
        self.read_lock = threading.Lock()
        self.write_lock = threading.Lock()
        self.readers = 0

    def acquire_read(self):
        """
        acquire_read
        Parameters
            self Description
        """
        with self.read_lock:
            self.readers += 1
            if self.readers == 1:
                self.write_lock.acquire()

    def release_read(self):
        """
        release_read
        Parametes
            self Description
        """
        with self.read_lock:
            self.readers -= 1
            if self.readers == 0:
                self.write_lock.release()

    def acquire_write(self):
        """
        acquire_write
        Parameters
            self Description
        """
        self.write_lock.acquire()

    def release_write(self):
        """
        release_write
        Parameters
            self Description
        """
        self.write_lock.release()
