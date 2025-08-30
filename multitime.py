import multiprocessing
import time

def task(name):
    print(f"{name} started")
    time.sleep(2)  # Simulate a time-consuming task
    print(f"{name} completed")

if __name__ == "__main__":
    start_time = time.time()

    p1 = multiprocessing.Process(target=task, args=("Process 1",))
    p2 = multiprocessing.Process(target=task, args=("Process 2",))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end_time = time.time()
    print(f"Total Execution Time (Processes): {end_time - start_time:.2f} seconds")
# start_time = time.time()
# task('No 1 ')
# task('No 2')
# end_time = time.time()
# print(f"Total Execution Time (Processes): {end_time - start_time:.2f} seconds")