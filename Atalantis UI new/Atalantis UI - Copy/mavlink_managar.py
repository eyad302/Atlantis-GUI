# src/rov_class.py
from pymavlink import mavutil
import time
import netifaces

from PySide6.QtCore import QThread, Signal


class Pixhawk(QThread):
    pixhawk_connected_status = Signal(bool)
    armed_status = Signal(bool)
    mode_status = Signal(int)      # 0 -> manual, 1 -> stabilize, 2 -> depth hold
    gain_changed = Signal(int)
    status_text = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.last_time_seen = 0
        self.connected = False
        self.thread_running = False

        self.__gripper_a_open = False
        self.__gripper_b_open = False
        self.__rotating_gripper = False

        self.armed = 0
        self.sent_armed = -1
        self.mode = ""
        self.sent_mode = ""

        self.__throttle_value = 1500
        self.__yaw_value = 1500
        self.__forward_value = 1500
        self.__lateral_value = 1500
        self.__gain = 100

        self.__vertical_allowence = 330
        self.__horizontal_allowence = 250

        self.pixhawk = None
        self.__device_ip = self.find_local_ip()

    def find_local_ip(self):
        for interface in netifaces.interfaces():
            try:
                addresses = netifaces.ifaddresses(interface).get(netifaces.AF_INET, [])
                for addr in addresses:
                    ip = addr.get("addr", "")
                    if ip.startswith("192.168.33."):
                        print(f"[PIXHAWK] Local IP found: {ip}")
                        return ip
            except Exception:
                continue

        print("[PIXHAWK] No local IP found, using 0.0.0.0")
        return "0.0.0.0"

    def run(self):
        self.thread_running = True

        try:
            self.status_text.emit(f"[PIXHAWK] Trying to connect using IP: {self.__device_ip}")
            print(f"[PIXHAWK] Connecting using IP: {self.__device_ip}")
            self.pixhawk = mavutil.mavlink_connection(
                f"udp:{self.__device_ip}:14561",
                autoreconnect=True,
                source_system=1
            )

            self.status_text.emit("[PIXHAWK] Waiting for heartbeat...")
            print("[PIXHAWK] Waiting for heartbeat...")
            self.pixhawk.wait_heartbeat(timeout=10)
            self.status_text.emit("[PIXHAWK] Heartbeat received!")
            print("[PIXHAWK] Heartbeat received!")
            self.last_time_seen = time.time()
        except Exception as e:
            self.status_text.emit(f"[PIXHAWK] Connection failed: {e}")
            print(f"[PIXHAWK] Connection failed: {e}")
            self.connected = False
            self.pixhawk_connected_status.emit(False)
            return

        while self.thread_running:
            try:
                msg = self.pixhawk.recv_match(blocking=False)

                if msg:
                    msg_type = msg.get_type()

                    if msg_type == "HEARTBEAT":
                        if not self.connected:
                            self.connected = True
                            self.pixhawk_connected_status.emit(True)
                            self.gain_changed.emit(self.__gain)
                            self.status_text.emit("[PIXHAWK] Connected")
                            print("[PIXHAWK] Connected")

                        self.armed = bool(
                            msg.base_mode & mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED
                        )
                        if self.armed != self.sent_armed:
                            self.sent_armed = self.armed
                            self.armed_status.emit(self.armed)
                            print(f"[PIXHAWK] Armed state changed: {self.armed}")

                        self.mode = mavutil.mode_string_v10(msg)
                        if self.mode != self.sent_mode:
                            self.sent_mode = self.mode
                            if self.mode == "MANUAL":
                                self.mode_status.emit(0)
                                print("[PIXHAWK] Mode changed to MANUAL")
                            elif self.mode == "STABILIZE":
                                self.mode_status.emit(1)
                                print("[PIXHAWK] Mode changed to STABILIZE")
                            elif self.mode == "ALT_HOLD":
                                self.mode_status.emit(2)
                                print("[PIXHAWK] Mode changed to ALT_HOLD")

                        self.last_time_seen = time.time()

                if time.time() - self.last_time_seen > 1.5:
                    if self.connected:
                        self.connected = False
                        self.sent_mode = ""
                        self.pixhawk_connected_status.emit(False)
                        self.status_text.emit("[PIXHAWK] Disconnected, trying to reconnect...")
                        print("[PIXHAWK] Disconnected, trying to reconnect...")

                time.sleep(0.02)
            except Exception as e:
                self.status_text.emit(f"[PIXHAWK] Run loop error: {e}")
                print(f"[PIXHAWK] Run loop error: {e}")
                time.sleep(0.5)

    # ===============================
    # ARM / DISARM
    # ===============================
    def arm(self):
        if self.connected and self.pixhawk:
            try:
                if not self.pixhawk.motors_armed():
                    self.pixhawk.arducopter_arm()
                    self.status_text.emit("[ARM] Arm command sent")
                    print("[ARM] Arm command sent")
                else:
                    self.status_text.emit("[ARM] Already armed")
                    print("[ARM] Already armed")
            except Exception as e:
                self.status_text.emit(f"[ARM] Arm failed: {e}")
                print(f"[ARM] Arm failed: {e}")

    def disarm(self):
        if self.connected and self.pixhawk:
            try:
                if self.pixhawk.motors_armed():
                    self.pixhawk.arducopter_disarm()
                    self.status_text.emit("[DISARM] Disarm command sent")
                    print("[DISARM] Disarm command sent")
                else:
                    self.status_text.emit("[DISARM] Already disarmed")
                    print("[DISARM] Already disarmed")
            except Exception as e:
                self.status_text.emit(f"[DISARM] Disarm failed: {e}")
                print(f"[DISARM] Disarm failed: {e}")

    def arm_disarm(self):
        if self.armed:
            self.disarm()
        else:
            self.arm()

    # ===============================
    # MODES
    # ===============================
    def set_mode(self, mode_name):
        if self.connected and self.pixhawk:
            try:
                mode_mapping = self.pixhawk.mode_mapping()
                if mode_name not in mode_mapping:
                    self.status_text.emit(f"[MODE] {mode_name} not supported")
                    print(f"[MODE] {mode_name} not supported")
                    return

                mode_id = mode_mapping[mode_name]
                self.pixhawk.mav.set_mode_send(
                    self.pixhawk.target_system,
                    mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
                    mode_id
                )
                self.status_text.emit(f"[MODE] Set mode command sent: {mode_name}")
                print(f"[MODE] Set mode command sent: {mode_name}")
            except Exception as e:
                self.status_text.emit(f"[MODE] Set mode failed: {e}")
                print(f"[MODE] Set mode failed: {e}")

    def manual_mode(self):
        self.set_mode("MANUAL")

    def stabilize_mode(self):
        self.set_mode("STABILIZE")

    def depth_hold_mode(self):
        self.set_mode("ALT_HOLD")

    # ===============================
    # GRIPPER / SERVO
    # ===============================
    def gripper_a(self):
        self.__gripper_a_open = not self.__gripper_a_open
        self.status_text.emit(f"[GRIPPER] Gripper A: {self.__gripper_a_open}")
        print(f"[GRIPPER] Gripper A: {self.__gripper_a_open}")

    def gripper_b(self):
        self.__gripper_b_open = not self.__gripper_b_open
        self.status_text.emit(f"[GRIPPER] Gripper B: {self.__gripper_b_open}")
        print(f"[GRIPPER] Gripper B: {self.__gripper_b_open}")

    def rotate_gripper(self):
        self.__rotating_gripper = not self.__rotating_gripper
        self.status_text.emit(f"[GRIPPER] Rotating gripper: {self.__rotating_gripper}")
        print(f"[GRIPPER] Rotating gripper: {self.__rotating_gripper}")

    def servo_up(self):
        self.status_text.emit("[SERVO] Servo up")
        print("[SERVO] Servo up")

    def servo_down(self):
        self.status_text.emit("[SERVO] Servo down")
        print("[SERVO] Servo down")

    # ===============================
    # GAIN
    # ===============================
    def gain_increase(self):
        self.__gain = min(100, self.__gain + 20)
        self.gain_changed.emit(self.__gain)
        self.status_text.emit(f"[GAIN] Increased to {self.__gain}")
        print(f"[GAIN] Increased to {self.__gain}")

    def gain_decrease(self):
        self.__gain = max(20, self.__gain - 20)
        self.gain_changed.emit(self.__gain)
        self.status_text.emit(f"[GAIN] Decreased to {self.__gain}")
        print(f"[GAIN] Decreased to {self.__gain}")

    # ===============================
    # ROV MOVEMENTS
    # ===============================
    def map_value(self, value, from_low, from_high, to_low, to_high):
        return round(((value - from_low) * (to_high - to_low) / (from_high - from_low) + to_low), 2)

    def throttle(self, value=0):
        value = self.map_value(value, -400, 400, -self.__vertical_allowence, self.__vertical_allowence)
        value *= self.__gain / 100
        self.__throttle_value += value
        print(f"[MOVE] Throttle: {self.__throttle_value}")

    def yaw(self, value=0):
        value = self.map_value(value, -400, 400, -self.__horizontal_allowence, self.__horizontal_allowence)
        value *= self.__gain / 100
        self.__yaw_value += value
        print(f"[MOVE] Yaw: {self.__yaw_value}")

    def forward(self, value=0):
        value = self.map_value(value, -400, 400, -self.__horizontal_allowence, self.__horizontal_allowence)
        value *= self.__gain / 100
        self.__forward_value += value
        print(f"[MOVE] Forward: {self.__forward_value}")

    def lateral(self, value=0):
        value = self.map_value(value, -400, 400, -self.__horizontal_allowence, self.__horizontal_allowence)
        value *= self.__gain / 100
        self.__lateral_value += value
        print(f"[MOVE] Lateral: {self.__lateral_value}")

    def reset_rov_movements(self):
        self.__throttle_value = 1500
        self.__yaw_value = 1500
        self.__forward_value = 1500
        self.__lateral_value = 1500

    def move_rov(self):
        rc_channel_values = [
            1500, 1500,
            int(self.__throttle_value),
            int(self.__yaw_value),
            int(self.__forward_value),
            int(self.__lateral_value),
            65535, 65535, 65535
        ]
        print(f"[MOVE_ROV] Sending RC channels: {rc_channel_values}")

        if self.connected and self.pixhawk:
            try:
                self.pixhawk.mav.rc_channels_override_send(
                    self.pixhawk.target_system,
                    self.pixhawk.target_component,
                    *rc_channel_values
                )
            except Exception as e:
                self.status_text.emit(f"[MOVE_ROV] Move failed: {e}")
                print(f"[MOVE_ROV] Move failed: {e}")
                time.sleep(2000)

        self.reset_rov_movements()

    # ===============================
    # STOP
    # ===============================
    def stop(self):
        self.thread_running = False
        try:
            if self.connected:
                self.disarm()
        except Exception:
            pass
        try:
            if self.pixhawk:
                self.pixhawk.close()
        except Exception:
            pass
        self.connected = False
        self.pixhawk_connected_status.emit(False)
        self.status_text.emit("[PIXHAWK] Thread stopped")
        print("[PIXHAWK] Thread stopped")
        self.quit()
        self.wait()