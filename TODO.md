# TODO

- Make device and connection cleanup reliable on normal shutdown and fatal errors.
- Clear RS485 serial buffers after failed reads before retrying.
- Add explicit timeouts and bounded retries with backoff for network output requests.
- Compensate for processing-time drift in monotonic sampling intervals, and bound slow device reads so they cannot stall the service indefinitely.
- Add tests for reconnect failures, error responses, signal-driven shutdown, and network outages.
- Add a startup diagnostic mode to validate configuration, device connections, and output endpoints.

CSV output is currently for debugging only; production persistence/recovery improvements are out of scope until that changes.
