import threading
import time
import random


class MemoryObject:
    def __init__(self, object_id, owner):
        self.object_id = object_id
        self.owner = owner
        self.marked = False


class MemoryManager:
    def __init__(self):
        self.memory_pool = []
        self.lock = threading.Lock()
        self.next_id = 1

    def allocate(self, thread_name):
        with self.lock:
            obj = MemoryObject(self.next_id, thread_name)
            self.next_id += 1

            obj.marked = True
            self.memory_pool.append(obj)

            print(
                f"{thread_name}: Created and allocated "
                f"Object {obj.object_id}"
            )

            return obj

    def release(self, obj, thread_name):
        with self.lock:
            obj.marked = False

            print(
                f"{thread_name}: Released "
                f"Object {obj.object_id}"
            )

    def mark_and_sweep(self):
        with self.lock:
            print("\n--- Starting Mark-and-Sweep Cleanup ---")

            active_objects = []

            for obj in self.memory_pool:
                if obj.marked:
                    print(
                        f"Object {obj.object_id} is marked "
                        "and remains in memory."
                    )
                    active_objects.append(obj)
                else:
                    print(
                        f"Object {obj.object_id} is unmarked "
                        "and has been reclaimed."
                    )

            self.memory_pool = active_objects

            print("--- Cleanup Complete ---\n")

    def display_memory(self):
        with self.lock:
            print("\n--- Current Memory Pool ---")

            if not self.memory_pool:
                print("Memory pool is empty.")
            else:
                for obj in self.memory_pool:
                    status = "Marked" if obj.marked else "Unmarked"

                    print(
                        f"Object {obj.object_id} | "
                        f"Owner: {obj.owner} | "
                        f"Status: {status}"
                    )

            print("---------------------------\n")


def worker(memory_manager, thread_id):
    thread_name = f"Thread {thread_id}"

    print(f"{thread_name}: Started")

    object1 = memory_manager.allocate(thread_name)

    time.sleep(random.uniform(0.1, 0.5))

    object2 = memory_manager.allocate(thread_name)

    time.sleep(random.uniform(0.1, 0.5))

    memory_manager.release(object1, thread_name)

    print(
        f"{thread_name}: Finished. "
        f"Object {object2.object_id} remains active."
    )


def main():
    memory_manager = MemoryManager()

    threads = []

    print("=== Concurrent Memory Management Simulation ===\n")

    for i in range(1, 4):
        thread = threading.Thread(
            target=worker,
            args=(memory_manager, i)
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("\nAll threads have completed.")

    memory_manager.display_memory()

    memory_manager.mark_and_sweep()

    memory_manager.display_memory()


if __name__ == "__main__":
    main()