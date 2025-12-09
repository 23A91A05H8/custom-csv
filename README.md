\# Custom CSV Reader and Writer



\## Objective

Build a CSV reader and writer from scratch in Python without using the built-in csv module.



\## Files

\- custom\_csv.py : Custom CSV reader and writer implementation

\- benchmark.py : Performance benchmarking



\## How to Use



\### Writing CSV

```python

from custom\_csv import CustomCsvWriter



writer = CustomCsvWriter("example.csv")

writer.write\_row(\["A", "B", "C"])

writer.close()



