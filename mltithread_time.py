import threading
import time

def task(name):
    print(f"{name} started")
    time.sleep(2)  # Simulate a time-consuming task
    print(f"{name} completed")

start_time = time.time()

t1 = threading.Thread(target=task, args=("Thread 1",))
t2 = threading.Thread(target=task, args=("Thread 2",))

t1.start()
t2.start()

t1.join()
t2.join()

end_time = time.time()
print(f"Total Execution Time (Threads): {end_time - start_time:.2f} seconds")
