"""
Pixhawk Arm Monitor
-------------------
Monitors the armed/disarmed state of a Pixhawk / ArduSub vehicle via MAVLink HEARTBEAT messages.

- Prints "1" when armed and "0" when disarmed (on state change)
- Periodic status print every 5 seconds
- Can be extended with callbacks, GPIO output, or integration with controller scripts
"""

from pymavlink import mavutil
import time


class PixhawkArmMonitor:
    """
    Monitors armed/disarmed state of a Pixhawk / ArduSub vehicle via MAVLink HEARTBEAT messages.
    """

    def __init__(self, connection_string='udpin:0.0.0.0:14550', timeout=30):
        """
        Args:
            connection_string: MAVLink connection string
                               Examples:
                                 - 'udp:127.0.0.1:14560'  (SITL)
                                 - 'udpin:0.0.0.0:14560'
                                 - '/dev/serial0'         (RPi UART)
                                 - '/dev/ttyACM0'         (USB)
            timeout:           seconds to wait for first heartbeat
        """
        self.connection_string = connection_string
        self.master = None
        self.last_armed = None
        self.last_print_time = time.time()
        self.running = False
        self.timeout = timeout

        self._connect()

    def _connect(self):
        """Connects to Pixhawk / SITL and waits for first heartbeat."""
        print(f"Connecting to Pixhawk/SITL on: {self.connection_string}")
        self.master = mavutil.mavlink_connection(self.connection_string)

        try:
            self.master.wait_heartbeat(timeout=self.timeout)
            print("Heartbeat received → Connected!")
            print(f"System ID: {self.master.target_system}, Component ID: {self.master.target_component}")
        except Exception as e:
            print(f"Failed to get initial heartbeat: {e}")
            raise SystemExit(1)

    def _process_heartbeat(self, msg):
        """Processes a heartbeat message to detect armed/disarmed state changes."""
        if msg is None:
            return

        current_armed = bool(msg.base_mode & 0x80)

        # First time seeing a state
        if self.last_armed is None:
            self.last_armed = current_armed
            initial_state = "ARMED" if current_armed else "DISARMED"
            print(f"Initial state set: {initial_state}")
            return

        # State changed
        if current_armed != self.last_armed:
            print("CHANGE DETECTED!")
            if current_armed:
                print("1 (ARMED)")
            else:
                print("0 (DISARMED)")
            self.last_armed = current_armed

    def run(self, debug=False, check_interval=0.25):
        """
        Start the monitoring loop (blocking call).

        Args:
            debug:          if True → prints every HEARTBEAT message
            check_interval: sleep time between checks (seconds)
        """
        if self.master is None:
            print("Not connected. Call _connect() first.")
            return

        self.running = True
        print("Monitoring armed/disarmed state... (Ctrl+C to stop)")

        try:
            while self.running:
                # Receive heartbeat
                msg = self.master.recv_match(
                    type='HEARTBEAT',
                    blocking=True,
                    timeout=1.2
                )

                if debug and msg is not None:
                    armed_bit = bool(msg.base_mode & 0x80)
                    print(f"HEARTBEAT: base_mode={msg.base_mode} | armed={armed_bit} | "
                          f"status={msg.system_status} | custom_mode={msg.custom_mode}")

                self._process_heartbeat(msg)

                # Periodic status print every 5 seconds
                if time.time() - self.last_print_time > 5:
                    state = "unknown" if self.last_armed is None else \
                            ("ARMED" if self.last_armed else "DISARMED")
                    print(f"[Alive check] Current known state: {state}")
                    self.last_print_time = time.time()

                time.sleep(check_interval)

        except KeyboardInterrupt:
            print("\nMonitoring stopped by user (Ctrl+C)")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            print("Done monitoring.")
            self.running = False


if __name__ == "__main__":
    # Choose connection string depending on setup:
    # SITL (UDP)
    monitor = PixhawkArmMonitor('udpin:0.0.0.0:14550')

    # Raspberry Pi (UART)
    # monitor = PixhawkArmMonitor('/dev/serial0', timeout=15)

    # Start monitoring
    monitor.run(debug=False)
