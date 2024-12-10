# IoT-Node-Producer-15Fps-optimized.py

![Screenshot from 2024-12-10 21-28-36](https://github.com/user-attachments/assets/d7064888-a83c-4454-b4d3-dcfa7060c225)

Kafka Producer Settings

    linger_ms and batch_size: These were set to optimize message batching and reduce network overhead.
        linger_ms=5: Allows messages to accumulate before sending, increasing throughput without waiting too long.
        batch_size=32 * 1024: Batches messages up to 32 KB before sending them. This improves throughput by reducing the number of requests made to Kafka.

    acks=0: By setting acks=0, the producer does not wait for acknowledgments from Kafka brokers, which improves performance at the cost of reliability. This is particularly useful for high-throughput streaming applications where occasional data loss is acceptable.

    max_in_flight_requests_per_connection=5: This increases the number of requests that can be in flight at once for a single Kafka connection, optimizing throughput by keeping the connection busy.

2. Optimized Video Capture

    Resolution and FPS Configuration: The resolution was set to a lower value (320x240), which reduces the amount of data processed and transmitted, improving performance. You can adjust this based on your actual use case if you need higher resolution.
    Compression (JPEG): Frames are compressed using JPEG with a quality setting of 50. This reduces the size of the image sent over Kafka, lowering network usage and improving transmission speed.

3. Consistent Frame Rate

    Frame Interval Management: The code calculates the time taken to process each frame (frame_processing_time) and adjusts the sleep time (sleep_time) to maintain a consistent FPS. This ensures that the frames are sent at a steady rate (30 FPS in your case), improving the performance consistency.

4. Logging FPS:

    The FPS calculation was improved by logging the FPS every second instead of after each frame, to avoid excessive logging. This reduces unnecessary log processing and helps maintain better performance.

5. Error Handling and Recovery

    The try-except block ensures that the code handles errors gracefully (e.g., failed frame capture or Kafka connection issues). This allows the system to recover and continue streaming without crashing, improving overall reliability during runtime.

6. Producer Reconnection Strategy

    The producer is set to automatically attempt reconnection every 5 seconds if the Kafka producer fails to connect, improving fault tolerance. This helps ensure the system remains operational even in case of network interruptions or Kafka downtime.
