# Linux Sentinel 
 

## Description

Linux Sentinel is a Python program that monitors CPU, RAM, and disk usage. It provides system information, including total and available memory and disk space. The program also detects high resource usage and records warnings in a log file with timestamps.


## Features

- **CPU Monitoring:** Checks CPU usage percentage and displays a warning when usage exceeds the set threshold.
- **RAM Monitoring:** Displays RAM usage percentage, total memory, and available memory. It also warns users when RAM usage becomes too high.
- **Disk Monitoring:** Checks disk usage percentage, total storage, and free disk space. A warning appears when disk usage reaches the threshold.
- **Event Logging:** Records high-usage warnings in a log file, including timestamps and severity levels.
- **Interactive Menu:** Allows users to select different monitoring options, view a full system report, and exit the program.


## Installation

1. Install Python 3 on your computer.
2. Download the Linux Sentinel project.
3. Open a terminal inside the project folder.
4. Install the required Python library:

   py -m pip install psutil

5. Run the program:

   py sentinel.py
