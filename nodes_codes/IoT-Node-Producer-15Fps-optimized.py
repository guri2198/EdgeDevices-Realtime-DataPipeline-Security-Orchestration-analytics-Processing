  GNU nano 5.4                                                                                                                                                                                                                                                                                                                                       test2.py                                                                                                                                                                                                                                                                                                                                                
import cv2
from kafka import KafkaProducer
import time
import logging
from datetime import datetime
import threading

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

# Kafka Configurations
kafka_servers = ['10.1.56.46:9092', '10.1.56.46:9093', '10.1.56.46:9094']
topic = 'FrontGateNode'

# Producer Creation
def create_producer(kafka_servers):
    while True:
        try:
            producer = KafkaProducer(
                bootstrap_servers=kafka_servers,
                linger_ms=5,
                batch_size=32 * 1024,  # 32 KB per batch
                acks=1,  # Leader acknowledgment for durability
                compression_type='snappy',  # Snappy compression for better performance
                max_in_flight_requests_per_connection=5
            )
            logging.info("Kafka producer created.")
            return producer
        except Exception as e:
            logging.error("Error creating Kafka producer: %s", e)
            time.sleep(5)

# Video Frame Capture & Sending
def send_video_frames(producer, topic, video_source=1, fps=30):
    cap = cv2.VideoCapture(video_source)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)  # Reduced resolution for performance
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
    cap.set(cv2.CAP_PROP_FPS, fps)  # Set camera FPS

    if not cap.isOpened():
        logging.error("Error: Could not open video source.")
        return

    frame_interval = 1.0 / fps
    start_time = time.time()
    frame_count = 0

    try:
        while True:
            frame_start_time = time.time()
            ret, frame = cap.read()
            if not ret:
                logging.warning("Warning: Failed to capture frame.")
                break

            # Compress frame with optimized JPEG quality (higher compression for performance)
            _, buffer = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 50])
            producer.send(topic, buffer.tobytes())
            frame_count += 1

            # Get current timestamp
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Ensure consistent frame rate by sleeping if necessary
            frame_processing_time = time.time() - frame_start_time
            sleep_time = frame_interval - frame_processing_time
            if sleep_time > 0:
                time.sleep(sleep_time)

            # Calculate and log FPS every second
            elapsed_time = time.time() - start_time
            if elapsed_time >= 1.0:  # Only calculate FPS every second
                fps_actual = frame_count / elapsed_time
                logging.info("Frame: %d, Topic: %s, Timestamp: %s, FPS: %.2f",
                             frame_count, topic, current_time, fps_actual)
                # Reset frame count and start time after logging FPS
                frame_count = 0
                start_time = time.time()
    except Exception as e:
        logging.error("Error: %s", e)
    finally:
        cap.release()
        logging.info("Video capture released.")

# Thread to handle video capture and sending
def video_thread(producer, topic):
    send_video_frames(producer, topic, fps=30)

if __name__ == "__main__":
    while True:
        producer = create_producer(kafka_servers)
        # Run video capture and send in a separate thread to avoid blocking the main loop
        video_thread_instance = threading.Thread(target=video_thread, args=(producer, topic))
        video_thread_instance.start()

        # Periodically ensure producer is alive, restart if necessary
        video_thread_instance.join()  # Wait for thread to finish (in case of any exception)
        producer.flush()
        producer.close()
        logging.info("Kafka producer closed. Restarting in 5 seconds...")
        time.sleep(5)





