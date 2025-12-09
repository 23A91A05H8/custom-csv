import csv
import time
from custom_csv import CustomCsvReader, CustomCsvWriter


def generate_data(rows=10000, cols=5):
    return [[f"cell_{i}_{j}" for j in range(cols)] for i in range(rows)]


def benchmark_custom(data):
    writer = CustomCsvWriter("custom.csv")
    start = time.time()
    writer.write_all(data)
    writer.close()
    write_time = time.time() - start

    start = time.time()
    reader = CustomCsvReader("custom.csv")
    for _ in reader:
        pass
    read_time = time.time() - start

    return write_time, read_time


def benchmark_builtin(data):
    start = time.time()
    with open("builtin.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerows(data)
    write_time = time.time() - start

    start = time.time()
    with open("builtin.csv") as f:
        r = csv.reader(f)
        for _ in r:
            pass
    read_time = time.time() - start

    return write_time, read_time


if __name__ == "__main__":
    data = generate_data()

    c_write, c_read = benchmark_custom(data)
    b_write, b_read = benchmark_builtin(data)

    print("CUSTOM CSV  - Write:", c_write, "Read:", c_read)
    print("BUILT-IN CSV - Write:", b_write, "Read:", b_read)
