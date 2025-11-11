from prometheus_client import start_http_server, Summary
import random
import time

# Create a metric to track the duration of the task
REQUEST_TIME = Summary('request_processing_seconds', 'Time spent processing request')

@REQUEST_TIME.time()
def process_request():
    time.sleep(random.random())

if __name__ == '__main__':
    # Start up the server to expose metrics.
    start_http_server(8001)
    while True:
        process_request()
	
