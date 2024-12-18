#!/bin/bash

# Define the file paths
FILES=(
    "BackGate"
    "FrontGate"
    "Labcam3"
    "Labcam5"
    "Labcam7"
    "MLStreams2"
    "MLStreamsMetadata"
    "TpLinkdashcam1"
    "video_frames"
    "__consumer_offsets"
    "Labcam1"
    "Labcam4"
    "Labcam6"
    "makerspace"
    "MLStreams3"
    "MLstreams"
    "TpLinkdashcam2"
    "Labcam2"
    "labcam5"
    "labcam7"
    "MLstreams2"
    "MLStreamsmetadata"
    "MLStreams"
    "TpLinkdashcam"
)

# Code to be copied into each file
CODE="
import cv2
import json
import time
import base64
from kafka import KafkaProducer
import threading
import queue
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Kafka Configurations
kafka_servers = ['10.1.56.46:9092', '10.1.56.46:9093', '10.1.56.46:9094']  # Kafka brokers
topic_name = 'FrontGate'  # Kafka topic name

# Create a queue for frames
frame_queue = queue.Queue(maxsize=100)

# Set up the Kafka producer with optimizations
producer = KafkaProducer(
    bootstrap_servers=kafka_servers,
    batch_size=16384,  # 16KB per batch
    linger_ms=10,  # Wait up to 10ms to accumulate more messages before sending
    compression_type='snappy',  # Snappy compression for efficient data transfer
    buffer_memory=67108864,  # 64MB buffer memory
    acks=1,  # Wait for acknowledgment from the leader broker
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Function to capture video frames from the camera (stream URL)
def capture_frames():
    stream_url = \"http://labcam1.local:9081\"  # Replace with your camera's stream URL
    cap = cv2.VideoCapture(stream_url)  # Open the video stream from the URL

    if not cap.isOpened():
        print(f\"Error: Unable to connect to stream at {stream_url}\")
        return

    while True:
        ret, frame = cap.read()
        if ret:
            # Resize the frame to reduce size (optional)
            frame_resized = cv2.resize(frame, (640, 480))  # Resize to 640x480
            frame_queue.put(frame_resized)
        time.sleep(0.1)  # Sleep to regulate FPS (adjust as needed)

# Function to process and send frames to Kafka
def process_and_send_frames():
    fps = 10.0  # Set target FPS to 10
    while True:
        if not frame_queue.empty():
            frame = frame_queue.get()
            timestamp = time.strftime(\"%Y-%m-%d %H:%M:%S\")
            # Encode the frame as JPEG (this reduces the size of the message)
            _, buffer = cv2.imencode('.jpg', frame)
            frame_data = buffer.tobytes()

            # Convert frame data to base64 to make it JSON serializable
            frame_data_base64 = base64.b64encode(frame_data).decode('utf-8')

            message = {
                'timestamp': timestamp,
                'frame': frame_data_base64,  # Use base64 encoded string
                'fps': fps,  # Adjust FPS
                'size': len(frame_data) / 1024  # Size in KB
            }
            # Send to Kafka
            producer.send(topic_name, value=message)

            # Print statements with color
            print(f\"{Fore.GREEN}Timestamp: {timestamp} | {Fore.YELLOW}Topic: {topic_name} | {Fore.CYAN}FPS: {fps} | {Fore.MAGENTA}Frame Size: {len(frame_data) / 1024:.2f} KB{Style.RESET_ALL}\")

        time.sleep(1 / fps)  # Adjust sleep for 10 FPS

# Start capture and processing threads
capture_thread = threading.Thread(target=capture_frames)
processing_thread = threading.Thread(target=process_and_send_frames)

capture_thread.daemon = True
processing_thread.daemon = True

capture_thread.start()
processing_thread.start()

# Keep the main thread alive
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print(f\"{Fore.RED}Shutting down producer...{Style.RESET_ALL}\")
    producer.close()
"

# Loop through each file and write the code into the .py files
for FILE in "${FILES[@]}"; do
    FILEPATH="/home/user/Producers/${FILE}.py"
    echo "Copying code to $FILEPATH"
    echo "$CODE" > "$FILEPATH"
done

echo "All files have been updated with the code!"
