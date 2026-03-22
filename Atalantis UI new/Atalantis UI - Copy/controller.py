import pygame
from PySide6.QtCore import QThread, Signal
import time


class JoystickManager(QThread):
    joystick_connected_signal = Signal(bool)
    scroll_camera_forward_signal = Signal()
    scroll_camera_backward_signal = Signal()
    arm_status_signal = Signal(bool)
    message_signal = Signal(str)

    def __init__(self, rov, platform="Windows"):
        super().__init__()
        self.rov = rov
        self.platform = platform

        self.thread_active = False
        self.selected_as_pilot = True
        self.joystick_connected = False

        self.joystick = None
        self.joystick_num_axes = 0
        self.joystick_num_buttons = 0
        self.joystick_num_hats = 0

        self.joystick_axes_data = []
        self.joystick_buttons_data = []
        self.joystick_last_buttons_data = [0] * 20
        self.joystick_hats_data = (0, 0)
        self.joystick_last_hat_0_data = 0
        self.joystick_last_hat_1_data = 0

        self.mapped_outputs = [0, 0, 0, 0, 0]
        self.movement_difference_factor = 400

        self.start()

    def map_value(self, value, from_low, from_high, to_low, to_high):
        return ((value - from_low) * (to_high - to_low) / (from_high - from_low) + to_low)

    def camera_forward(self):
        self.scroll_camera_forward_signal.emit()

    def camera_backward(self):
        self.scroll_camera_backward_signal.emit()

    def run(self):
        self.thread_active = True
        pygame.init()
        pygame.joystick.init()
        clock = pygame.time.Clock()

        while self.thread_active:
            pygame.event.pump()
            count = pygame.joystick.get_count()

            if count == 0:
                if self.joystick_connected:
                    self.joystick_connected = False
                    self.joystick_connected_signal.emit(False)
                    self.message_signal.emit("No joystick connected")
                clock.tick(30)
                continue

            if not self.joystick_connected:
                self.joystick_connected = True
                self.joystick_connected_signal.emit(True)
                self.message_signal.emit("Joystick connected")

            if not self.selected_as_pilot:
                clock.tick(30)
                continue

            if self.joystick is None:
                self.joystick = pygame.joystick.Joystick(0)
                self.joystick.init()
                self.joystick_num_axes = self.joystick.get_numaxes()
                self.joystick_num_buttons = self.joystick.get_numbuttons()
                self.joystick_num_hats = self.joystick.get_numhats()

                if len(self.joystick_last_buttons_data) < self.joystick_num_buttons:
                    self.joystick_last_buttons_data = [0] * self.joystick_num_buttons

            pygame.event.pump()

            self.joystick_axes_data = []
            self.joystick_buttons_data = []
            self.joystick_hats_data = (0, 0)
            self.mapped_outputs = [0, 0, 0, 0, 0]

            for i in range(self.joystick_num_axes):
                val = self.joystick.get_axis(i)
                if abs(val) < 0.1:
                    val = 0
                self.joystick_axes_data.append(round(val, 2))

            for i in range(self.joystick_num_buttons):
                self.joystick_buttons_data.append(self.joystick.get_button(i))

            if self.joystick_num_hats > 0:
                self.joystick_hats_data = self.joystick.get_hat(0)

            try:
                if self.platform == "Linux":
                    if len(self.joystick_axes_data) >= 6:
                        self.joystick_axes_data[2] = self.map_value(self.joystick_axes_data[2], -1, 1, 0, 1)
                        self.joystick_axes_data[5] = self.map_value(self.joystick_axes_data[5], -1, 1, 0, 1)

                        self.mapped_outputs[0] = int(-self.movement_difference_factor * self.joystick_axes_data[1])  # forward
                        self.mapped_outputs[1] = int(self.movement_difference_factor * self.joystick_axes_data[0])   # lateral
                        self.mapped_outputs[2] = int(-self.movement_difference_factor * self.joystick_axes_data[4])  # throttle
                        self.mapped_outputs[3] = int(self.movement_difference_factor * self.joystick_axes_data[3])   # yaw
                        self.mapped_outputs[4] = int(
                            self.movement_difference_factor * self.joystick_axes_data[5]
                            - self.movement_difference_factor * self.joystick_axes_data[2]
                        )

                elif self.platform == "Windows":
                    if len(self.joystick_axes_data) >= 6:
                        self.joystick_axes_data[4] = self.map_value(self.joystick_axes_data[4], -1, 1, 0, 1)
                        self.joystick_axes_data[5] = self.map_value(self.joystick_axes_data[5], -1, 1, 0, 1)

                        self.mapped_outputs[0] = int(-self.movement_difference_factor * self.joystick_axes_data[1])  # forward
                        self.mapped_outputs[1] = int(self.movement_difference_factor * self.joystick_axes_data[0])   # lateral
                        self.mapped_outputs[2] = int(-self.movement_difference_factor * self.joystick_axes_data[3])  # throttle
                        self.mapped_outputs[3] = int(self.movement_difference_factor * self.joystick_axes_data[2])   # yaw
                        self.mapped_outputs[4] = int(
                            -self.movement_difference_factor * self.joystick_axes_data[4]
                            + self.movement_difference_factor * self.joystick_axes_data[5]
                        )

                # send movement to ROV
                self.send_axis_commands()

                if getattr(self.rov, "connected", False) and getattr(self.rov, "armed", False):
                    if hasattr(self.rov, "move_rov"):
                        self.rov.move_rov()

                self.handle_buttons()
                self.handle_hat()

            except Exception as e:
                self.message_signal.emit(f"Joystick error: {e}")

            clock.tick(50)

    def send_axis_commands(self):
        try:
            if hasattr(self.rov, "forward"):
                self.rov.forward(self.mapped_outputs[0])

            if hasattr(self.rov, "lateral"):
                self.rov.lateral(self.mapped_outputs[1])

            if hasattr(self.rov, "throttle"):
                self.rov.throttle(self.mapped_outputs[2])

            if hasattr(self.rov, "yaw"):
                self.rov.yaw(self.mapped_outputs[3])

        except Exception as e:
            self.message_signal.emit(f"Axis send error: {e}")

    def handle_buttons(self):
        for i in range(self.joystick_num_buttons):
            current = self.joystick_buttons_data[i]
            last = self.joystick_last_buttons_data[i]

            if current == 1 and last == 0:
                self.process_button_press(i)

        self.joystick_last_buttons_data = self.joystick_buttons_data.copy()

    def process_button_press(self, button_index):
        try:
            # Xbox common mapping
            if button_index == 7:  # Start
                if hasattr(self.rov, "arm"):
                    ok = self.rov.arm()
                    self.arm_status_signal.emit(True)
                    self.message_signal.emit("ARM pressed")

            elif button_index == 6:  # Back
                if hasattr(self.rov, "disarm"):
                    ok = self.rov.disarm()
                    self.arm_status_signal.emit(False)
                    self.message_signal.emit("DISARM pressed")

            elif button_index == 4:  # LB
                self.camera_backward()

            elif button_index == 5:  # RB
                self.camera_forward()

        except Exception as e:
            self.message_signal.emit(f"Button error: {e}")

    def handle_hat(self):
        x, y = self.joystick_hats_data

        if x != self.joystick_last_hat_0_data:
            if x == 1:
                if hasattr(self.rov, "gain_increase"):
                    self.rov.gain_increase()
            elif x == -1:
                if hasattr(self.rov, "gain_decrease"):
                    self.rov.gain_decrease()

        if y != self.joystick_last_hat_1_data:
            if y == 1:
                if hasattr(self.rov, "servo_up"):
                    self.rov.servo_up()
            elif y == -1:
                if hasattr(self.rov, "servo_down"):
                    self.rov.servo_down()

        self.joystick_last_hat_0_data = x
        self.joystick_last_hat_1_data = y

    def update_mappings(self, new_map):
        # optional for later custom comboBox mapping
        self.message_signal.emit(f"Joystick mappings updated: {new_map}")

    def stop(self):
        self.thread_active = False
        try:
            if self.joystick is not None:
                self.joystick.quit()
        except:
            pass

        try:
            pygame.joystick.quit()
            pygame.quit()
        except:
            pass

        self.quit()
        self.wait(1000)