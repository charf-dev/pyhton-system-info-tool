import platform
import psutil

print("=== MY FIRST DEV TOOL ===\n")

print("OS:", platform.system())
print("Version:", platform.release())
print("Machine:", platform.machine())

cpu_percent = psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu_percent, "%")

memory = psutil.virtual_memory()
print("RAM Total:", round(memory.total / (1024**3), 2), "GB")
print("RAM Used:", round(memory.used / (1024**3), 2), "GB")
print("RAM Free:", round(memory.available / (1024**3), 2), "GB")
