import subprocess
import os

exe_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Pet_Square.exe"
)

while True:
    subprocess.Popen([exe_path])