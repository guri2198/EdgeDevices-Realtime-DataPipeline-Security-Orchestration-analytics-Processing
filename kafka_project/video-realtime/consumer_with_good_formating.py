import cv2
from kafka import KafkaConsumer
import numpy as np
import time
from datetime import datetime

# ANSI escape codes for formatting
BOLD = '\033[1m'
RESET = '\033[0m'
CYAN = '\033[96m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
MAGENTA = '\033[95m'
RED = '\033[91m'
BLUE = '\033[94m'
UNDERLINE = '\033[4m'

# Box-drawing characters
TOP_LEFT = '┌'
TOP_RIGHT = '┐'
BOTTOM_LEFT = '└'
BOTTOM_RIGHT = '┘'
HORIZONTAL = '─'
VERTICAL = '│'
JOIN = '┼'

# Status message box-drawing and colors
STATUS_HORIZONTAL = '─'
STATUS_VERTICAL = '│'

# Kafka consumer setup
topic = 'LabNode2'
consumer = KafkaConsumer(
    topic,
    bootstrap_servers=['10.1.56.46:9093'],
    auto_offset_reset='Earliest',
    enable_auto_commit=True,
    group_id='LabNode2'
)

# Initialize FPS calculation
frame_count = 0
start_time = time.time()
status_start_time = time.time()

# Header with box drawing and colors
def print_boxed_header():
    width = 80
    print(f"{BOLD}{CYAN}{TOP_LEFT}{HORIZONTAL * (width - 2)}{TOP_RIGHT}{RESET}")
    print(f"{BOLD}{YELLOW}{VERTICAL} {UNDERLINE}{'Timestamp':<30}{RESET} {UNDERLINE}{'Topic':<30}{RESET} {UNDERLINE}{'Consuming FPS':<20}{RESET} {VERTICAL}{RESET}")
    print(f"{BOLD}{CYAN}{JOIN}{HORIZONTAL * (width - 2)}{JOIN}{RESET}")

# Function to print status messages
def print_status_message():
    width = 60
    print(f"{BOLD}{BLUE}{STATUS_HORIZONTAL * width}{RESET}")
    print(f"{BOLD}{BLUE}{STATUS_VERTICAL} {BOLD}{RESET} REALTIME STREAMING DATA PIPELINE {BOLD}{BLUE}{STATUS_VERTICAL}{RESET}")
    print(f"{BOLD}{BLUE}{STATUS_VERTICAL} {BOLD}{RESET} KAFKA CONSUMER {BOLD}{BLUE}{STATUS_VERTICAL}{RESET}")
    print(f"{BOLD}{BLUE}{STATUS_HORIZONTAL * width}{RESET}")

print_boxed_header()

for message in consumer:
    # Decode the frame received from Kafka
    np_array = np.frombuffer(message.value, np.uint8)
    frame = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

    # Display the received video frame
    cv2.imshow('Received Video', frame)

    # Throttle frame display (add delay to match a realistic FPS, like 30 FPS)
    time.sleep(1 / 30.0)  # Add a 30ms delay for approx. 30 FPS

    # Increment frame count
    frame_count += 1

    # Get the current timestamp for the frame
    current_timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Calculate elapsed time
    elapsed_time = time.time() - start_time
    status_elapsed_time = time.time() - status_start_time

    # Calculate FPS every second
    if elapsed_time >= 1.0:
        fps = frame_count / elapsed_time
        print(f"{BOLD}{GREEN}{VERTICAL} {current_timestamp:<30}{RESET} {MAGENTA}{topic:<30}{RESET} {RED}{fps:<20.2f}{RESET} {VERTICAL}{RESET}")
        frame_count = 0
        start_time = time.time()  # Reset time and frame count for next interval

    # Print status message every 10 seconds
    if status_elapsed_time >= 10.0:
        print_status_message()
        status_start_time = time.time()  # Reset status time

    # Exit when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
