from pathlib import Path
import psutil
from datetime import datetime


LOG_FILE = Path(__file__).resolve().parent / 'sentinel.log'


def main_menu():
    print('LINUX SENTINEL v1.0')
    print('1. Check CPU Usage\n2. Check RAM Usage\n3. Check Disk Usage\n4. Full System Report\n5. Exit')


def check_cpu():
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f'CPU Usage: {cpu_usage}%')
    if cpu_usage > 85:
        print('WARNING: High CPU usage detected!')
        log_event('WARNING', 'High CPU usage detected!')


def check_ram():
    ram = psutil.virtual_memory()
    print(f'RAM Usage: {ram.percent}%')
    print(f'Total RAM: {ram.total / (1024 ** 3):.2f} GiB')
    print(f'Available RAM: {ram.available / (1024 ** 3):.2f} GiB') 
    if ram.percent > 50:
        print('WARNING: High RAM usage detected!')
        log_event('WARNING', 'High RAM usage detected!')


def check_disk():
    disk = psutil.disk_usage('C:\\')
    print(f'Disk Total: {disk.total / (1024 ** 3):.2f} GiB')
    print(f'Free Disk Space: {disk.free / (1024 ** 3):.2f} GiB')
    print(f'Disk Usage: {disk.percent}%')
    if disk.percent >= 85:
        print('WARNING: High Disk usage detected!')
        log_event('WARNING', 'High Disk usage detected!')


def full_system_report():
    check_cpu()
    check_ram()
    check_disk()
    

def log_event(level, message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    with open(LOG_FILE, 'a') as file:
        file.write(f'{timestamp} | {level} | {message}\n')
    

while True:
    main_menu()
    choice = input('Enter your choice: ')

    if choice == '5':
        print('Goodbye')
        break
        

    elif choice == '1':
        check_cpu()

    elif choice == '2':
        check_ram()

    elif choice == '3':
        check_disk()

    elif choice == '4':
        full_system_report()

    else:
        print('Invalid choice. try again!')
