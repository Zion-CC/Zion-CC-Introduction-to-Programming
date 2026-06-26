import os
os.system("cls")

import statistics

data = [12, 15, 22, 8, 19, 30, 12]

mean_value = statistics.mean(data)
median_value = statistics.median(data)
mode_value = statistics.mode(data)

print("Mean:", mean_value)
print("Median:", median_value)
print("Mode:", mode_value)