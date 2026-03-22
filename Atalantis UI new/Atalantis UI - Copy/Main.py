import sys
import os
import json
import time
import gc
import pygame

from PySide6.QtWidgets import QApplication, QMainWindow, QSizePolicy
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap

from ui_form import Ui_MainWindow
from camera_thread import CameraThread
from controller import JoystickManager
from mavlink_managar import Pixhawk

SETTINGS_FILE = "settings.json"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        print("=" * 60)
        print("[APP] Starting ROV GUI...")
        print("=" * 60)

        self.closing = False
        self.real_telemetry_received = False

        # ==========================
        # UI SETUP
        # ==========================
        print("[UI] Loading UI...")
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        print("[UI] UI loaded successfully")

        if hasattr(self.ui, "gridLayout"):
            self.ui.gridLayout.setSpacing(0)
            self.ui.gridLayout.setContentsMargins(0, 0, 0, 0)
            print("[UI] Grid layout margins/spaces adjusted")

        # ==========================
        # CAMERA UI SETUP
        # ==========================
        print("[CAM] Preparing camera UI objects...")

        self.cam_labels = [
            self.ui.Cam1Label,
            #self.ui.Cam2Label,
            self.ui.Cam3Label,
            self.ui.Cam4Label
        ]

        self.full_pages = [
            self.ui.Cam1FullPage,
            self.ui.Cam2FullPage,
            self.ui.Cam3FullPage,
            self.ui.Cam4FullPage
        ]

        self.full_labels = [
            getattr(self.ui, "Cam1FullLabel", None),
            getattr(self.ui, "Cam2FullLabel", None),
            getattr(self.ui, "Cam3FullLabel", None),
            getattr(self.ui, "Cam4FullLabel", None)
        ]

        self.cam_checkboxes = [
            self.ui.Cam1,
            self.ui.Cam2,
            self.ui.Cam3,
            self.ui.Cam4
        ]

        self.cam_pipelines = [
            'udpsrc port=5000 caps="application/x-rtp, media=video, clock-rate=90000, encoding-name=H264, payload=96" ! queue max-size-buffers=1 leaky=downstream ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! appsink drop=true max-buffers=1 sync=false',
            'udpsrc port=5001 caps="application/x-rtp, media=video, clock-rate=90000, encoding-name=H264, payload=96" ! queue max-size-buffers=1 leaky=downstream ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! appsink drop=true max-buffers=1 sync=false',
            'udpsrc port=5002 caps="application/x-rtp, media=video, clock-rate=90000, encoding-name=H264, payload=96" ! queue max-size-buffers=1 leaky=downstream ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! appsink drop=true max-buffers=1 sync=false',
            'udpsrc port=5003 caps="application/x-rtp, media=video, clock-rate=90000, encoding-name=H264, payload=96" ! queue max-size-buffers=1 leaky=downstream ! rtph264depay ! h264parse ! avdec_h264 ! videoconvert ! appsink drop=true max-buffers=1 sync=false',
        ]

        self.cameras = [None] * 4
        self.cam_enabled = [False] * 4
        self.last_frame_time = [0.0] * 4
        self.frame_interval = 1 / 20.0

        for i, lbl in enumerate(self.cam_labels):
            lbl.setScaledContents(False)
            lbl.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
            lbl.setMinimumSize(1, 1)
            lbl.setAlignment(Qt.AlignCenter)
            self.show_no_signal(lbl, i)

        for i, lbl in enumerate(self.full_labels):
            if lbl:
                lbl.setScaledContents(False)
                lbl.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Ignored)
                lbl.setMinimumSize(1, 1)
                lbl.setAlignment(Qt.AlignCenter)
                self.show_no_signal(lbl, i)

        for i, cb in enumerate(self.cam_checkboxes):
            cb.toggled.connect(self.make_cam_toggle(i))
            print(f"[CAM] Checkbox connected for CAM {i + 1}")

        print("[CAM] Camera UI setup done")

        # ==========================
        # PIXHAWK
        # ==========================
        print("[PIXHAWK] Creating Pixhawk object...")
        self.rov = Pixhawk()

        self.rov.pixhawk_connected_status.connect(self.on_pixhawk_connection)
        self.rov.armed_status.connect(self.on_armed_status)
        self.rov.mode_status.connect(self.on_mode_status)
        self.rov.gain_changed.connect(self.on_gain_changed)
        self.rov.status_text.connect(self.on_status_text)

        if hasattr(self.rov, "telemetry_updated"):
            self.rov.telemetry_updated.connect(self.on_telemetry_received)
            print("[PIXHAWK] Telemetry signal connected")

        self.ui.StutusLabel.setStyleSheet(
            "background-color:#c0392b; border-radius:6px;"
        )
        print("[PIXHAWK] Status label initialized to DISCONNECTED")

        # ==========================
        # JOYSTICK
        # ==========================
        print("[JOY] Creating joystick manager...")
        self.joystick_manager = JoystickManager(self.rov)
        print("[JOY] Joystick manager created")

        # ==========================
        # COMBOBOXES
        # ==========================
        self.joy_list = [
            "None",
            "(A)", "(B)", "(X)", "(Y)",
            "(LB)", "(RB)", "(Back)", "(Start)",
            "Axis 0 (LX)", "Axis 1 (LY)", "Axis 2 (LT)",
            "Axis 3 (RX)", "Axis 4 (RY)", "Axis 5 (RT)"
        ]

        self.all_combos = [
            self.ui.comboBox, self.ui.comboBox_2, self.ui.comboBox_3,
            self.ui.comboBox_4, self.ui.comboBox_5, self.ui.comboBox_6,
            self.ui.comboBox_7, self.ui.comboBox_8, self.ui.comboBox_9,
            self.ui.comboBox_10, self.ui.comboBox_11, self.ui.comboBox_12,
            self.ui.comboBox_13, self.ui.comboBox_14, self.ui.comboBox_15,
            self.ui.comboBox_16, self.ui.comboBox_17, self.ui.comboBox_18,
            self.ui.comboBox_19, self.ui.comboBox_20, self.ui.comboBox_21
        ]

        for i, combo in enumerate(self.all_combos, start=1):
            combo.clear()
            combo.addItems(self.joy_list)
            combo.currentIndexChanged.connect(self.save_settings)
            print(f"[SETTINGS] ComboBox {i} initialized")

        # ==========================
        # TIMERS
        # ==========================
        print("[TIMER] Creating timers...")

        self.gc_timer = QTimer(self)
        self.gc_timer.timeout.connect(gc.collect)
        self.gc_timer.start(5000)
        print("[TIMER] Garbage collector timer started")

        self.move_timer = QTimer(self)
        self.move_timer.timeout.connect(self.safe_move_rov)
        self.move_timer.start(100)
        print("[TIMER] ROV move timer started")

        self.telemetry_timer = QTimer(self)
        self.telemetry_timer.timeout.connect(self.update_dummy_telemetry)
        self.telemetry_timer.start(700)
        print("[TIMER] Telemetry UI timer started")

        # ==========================
        # BUTTONS
        # ==========================
        print("[UI] Connecting buttons...")

        self.ui.Home_btn.clicked.connect(lambda: self.switch_page(0))
        self.ui.CamsButton.clicked.connect(lambda: self.switch_page(1))
        self.ui.SettingsButton.clicked.connect(lambda: self.switch_page(self.ui.SettingsPage))

        self.ui.Arm_btn.clicked.connect(self.on_arm_clicked)
        self.ui.Dis_Arm_btn.clicked.connect(self.on_disarm_clicked)

        if hasattr(self.ui, "ManualButton"):
            self.ui.ManualButton.clicked.connect(self.on_manual_clicked)
            print("[MODE] Manual button connected")

        if hasattr(self.ui, "StabilizeButton"):
            self.ui.StabilizeButton.clicked.connect(self.on_stabilize_clicked)
            print("[MODE] Stabilize button connected")

        if hasattr(self.ui, "DepthHoldButton"):
            self.ui.DepthHoldButton.clicked.connect(self.on_depth_hold_clicked)
            print("[MODE] Depth Hold button connected")

        self.ui.ShutDownButton.clicked.connect(self.close_all_cams)
        self.ui.Close.clicked.connect(self.close_all_cams)

        print("[UI] Buttons connected")

        # ==========================
        # LOAD SETTINGS
        # ==========================
        print("[SETTINGS] Loading saved settings...")
        self.load_settings()
        self.sync_joystick_with_gui()
        self.switch_page(0)
        print("[SETTINGS] Settings loaded")

        # ==========================
        # DELAYED START
        # ==========================
        print("[APP] Scheduling delayed startup tasks...")
        QTimer.singleShot(300, self.start_pixhawk_safe)

        for i in range(4):
            QTimer.singleShot(700 + i * 300, lambda idx=i: self.enable_camera_startup(idx))

        print("[APP] Startup complete")
        print("=" * 60)

    # ==========================
    # PAGE SWITCH
    # ==========================
    def switch_page(self, page):
        try:
            if isinstance(page, int):
                self.ui.stackedWidget.setCurrentIndex(page)
                print(f"[PAGE] Switched to page index {page}")
            else:
                self.ui.stackedWidget.setCurrentWidget(page)
                print("[PAGE] Switched to page widget")
        except Exception as e:
            print("[PAGE] Switch error:", e)

    # ==========================
    # DELAYED START
    # ==========================
    def start_pixhawk_safe(self):
        try:
            print("[PIXHAWK] Starting Pixhawk thread...")
            self.rov.start()
            print("[PIXHAWK] Pixhawk thread start requested")
        except Exception as e:
            print("[PIXHAWK] Start error:", e)

    def enable_camera_startup(self, index):
        try:
            print(f"[CAM] Startup enabling CAM {index + 1}")
            self.cam_checkboxes[index].setChecked(True)
        except Exception as e:
            print(f"[CAM] Startup enable error CAM {index + 1}:", e)

    # ==========================
    # CAMERA
    # ==========================
    def make_cam_toggle(self, index):
        return lambda checked: self.toggle_camera(index, checked)

    def toggle_camera(self, index, enabled):
        self.cam_enabled[index] = enabled

        if enabled:
            print(f"[CAM {index + 1}] Toggle ON")
            if self.cameras[index] is None:
                try:
                    print(f"[CAM {index + 1}] Loading stream...")
                    self.show_loading(self.cam_labels[index], index)
                    if self.full_labels[index]:
                        self.show_loading(self.full_labels[index], index)

                    cam = CameraThread(self.cam_pipelines[index])
                    cam.frame_ready.connect(self.make_frame_handler(index), Qt.QueuedConnection)
                    cam.stream_lost.connect(lambda idx=index: self.handle_stream_lost(idx), Qt.QueuedConnection)

                    self.cameras[index] = cam
                    cam.start()

                    print(f"[CAM {index + 1}] Camera thread started")
                except Exception as e:
                    print(f"[CAM {index + 1}] Start error:", e)
                    self.show_no_signal(self.cam_labels[index], index)
                    if self.full_labels[index]:
                        self.show_no_signal(self.full_labels[index], index)
            else:
                print(f"[CAM {index + 1}] Already running")
        else:
            print(f"[CAM {index + 1}] Toggle OFF")
            cam = self.cameras[index]
            if cam is not None:
                try:
                    print(f"[CAM {index + 1}] Stopping camera thread...")
                    cam.stop()
                    print(f"[CAM {index + 1}] Stop requested")
                except Exception as e:
                    print(f"[CAM {index + 1}] Stop error:", e)
                self.cameras[index] = None

            self.show_no_signal(self.cam_labels[index], index)
            if self.full_labels[index]:
                self.show_no_signal(self.full_labels[index], index)

    def handle_stream_lost(self, index):
        print(f"[CAM {index + 1}] Stream lost")
        if index < len(self.cam_labels):
            self.show_no_signal(self.cam_labels[index], index)
        if index < len(self.full_labels) and self.full_labels[index]:
            self.show_no_signal(self.full_labels[index], index)

    def make_frame_handler(self, index):
        def handler(image):
            if self.closing:
                return

            if not self.cam_enabled[index]:
                return

            now = time.time()
            if now - self.last_frame_time[index] < self.frame_interval:
                return
            self.last_frame_time[index] = now

            current_page = self.ui.stackedWidget.currentWidget()
            target = None

            if current_page == self.ui.HomePage:
                target = self.cam_labels[index]
            elif current_page == self.full_pages[index]:
                target = self.full_labels[index]

            if target is None:
                return

            size = target.size()
            if size.width() < 5 or size.height() < 5:
                return

            try:
                pix = QPixmap.fromImage(image)
                scaled = pix.scaled(size, Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
                target.setText("")
                target.setStyleSheet("")
                target.setPixmap(scaled)
            except Exception as e:
                print(f"[CAM {index + 1}] Frame draw error:", e)

        return handler

    def show_loading(self, label, cam_index):
        if label is None:
            return
        label.clear()
        label.setText(f"CAM {cam_index + 1}\nLOADING...")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("""
            QLabel {
                background-color: black;
                color: yellow;
                font-size: 22px;
                font-weight: bold;
                border: 2px solid #333;
            }
        """)

    def show_no_signal(self, label, cam_index):
        if label is None:
            return
        label.clear()
        label.setText(f"CAM {cam_index + 1}\nNO SIGNAL")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("""
            QLabel {
                background-color: black;
                color: red;
                font-size: 22px;
                font-weight: bold;
                border: 2px solid #333;
            }
        """)

    # ==========================
    # KEYBOARD
    # ==========================
    def keyPressEvent(self, event):
        key_map = {
            Qt.Key_1: self.ui.Cam1FullPage,
            Qt.Key_2: self.ui.Cam2FullPage,
            Qt.Key_3: self.ui.Cam3FullPage,
            Qt.Key_4: self.ui.Cam4FullPage
        }

        if event.key() in key_map:
            print(f"[KEY] Full screen CAM key pressed: {event.key()}")
            self.ui.stackedWidget.setCurrentWidget(key_map[event.key()])
        elif event.key() == Qt.Key_Escape:
            print("[KEY] Escape pressed -> back to home")
            self.switch_page(0)
        else:
            super().keyPressEvent(event)

    # ==========================
    # PIXHAWK SIGNALS
    # ==========================
    def on_pixhawk_connection(self, connected):
        if connected:
            print("[PIXHAWK] Connected")
            self.ui.StutusLabel.setStyleSheet(
                "background-color:#27ae60; border-radius:6px;"
            )
        else:
            print("[PIXHAWK] Disconnected")
            self.ui.StutusLabel.setStyleSheet(
                "background-color:#c0392b; border-radius:6px;"
            )

    def on_armed_status(self, armed):
        if armed:
            print("[ARM] ROV ARMED")
        else:
            print("[ARM] ROV DISARMED")

    def on_mode_status(self, mode):
        if mode == 0:
            self.ui.mode.setText("MANUAL")
            print("[MODE] MANUAL")
        elif mode == 1:
            self.ui.mode.setText("STABILIZE")
            print("[MODE] STABILIZE")
        elif mode == 2:
            self.ui.mode.setText("DEPTH HOLD")
            print("[MODE] DEPTH HOLD")
        else:
            self.ui.mode.setText("UNKNOWN")
            print(f"[MODE] UNKNOWN ({mode})")

    def on_gain_changed(self, gain):
        print("[GAIN] Gain changed:", gain)

    def on_status_text(self, text):
        print("[STATUS TEXT]", text)

    def safe_move_rov(self):
        if self.closing:
            return
        try:
            self.rov.move_rov()
        except Exception as e:
            print("[MOVE] move_rov error:", e)

    # ==========================
    # TELEMETRY
    # ==========================
    def on_telemetry_received(self, depth, volt, curr, mode_status):
        self.real_telemetry_received = True
        print(f"[TELEMETRY] Depth={depth:.2f} m | Voltage={volt:.2f} V | Current={curr:.2f} A | Mode={mode_status}")
        self.update_telemetry_ui(depth, volt, curr, mode_status)

    def update_telemetry_ui(self, depth, volt, curr, mode_status):
        try:
            self.ui.depth.setText(f"Depth: {depth:.2f} m")
            self.ui.volt.setText(f"Voltage: {volt:.2f} V")
            self.ui.current.setText(f"Current: {curr:.2f} A")
            self.ui.mode.setText(str(mode_status))
        except Exception as e:
            print("[TELEMETRY] UI update error:", e)

    def update_dummy_telemetry(self):
        if self.closing or self.real_telemetry_received:
            return
        self.ui.depth.setText("Depth: 0.00 m")
        self.ui.volt.setText("Voltage: 0.00 V")
        self.ui.current.setText("Current: 0.00 A")

    # ==========================
    # JOYSTICK SETTINGS
    # ==========================
    def sync_joystick_with_gui(self):
        def parse_idx(text):
            if not text or text == "None":
                return -1
            if "Axis" in text:
                try:
                    return int(text.split(" ")[1])
                except Exception:
                    return -1
            return -1

        new_map = {
            "forward": parse_idx(self.ui.comboBox.currentText()),
            "lateral": parse_idx(self.ui.comboBox_2.currentText()),
            "yaw": parse_idx(self.ui.comboBox_3.currentText()),
            "throttle": parse_idx(self.ui.comboBox_4.currentText()),
            "arm": parse_idx(self.ui.comboBox_17.currentText()),
            "disarm": parse_idx(self.ui.comboBox_18.currentText()),
        }

        try:
            self.joystick_manager.update_mappings(new_map)
            print("[JOY] Mappings updated:", new_map)
        except Exception as e:
            print("[JOY] Mapping error:", e)

    def save_settings(self):
        data = {
            "combo_values": {
                f"combo_{i}": combo.currentText()
                for i, combo in enumerate(self.all_combos, start=1)
            }
        }

        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            print("[SETTINGS] Saved successfully")
            self.sync_joystick_with_gui()
        except Exception as e:
            print("[SETTINGS] Save error:", e)

    def load_settings(self):
        if not os.path.exists(SETTINGS_FILE):
            print("[SETTINGS] No settings file found")
            return

        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            combo_values = data.get("combo_values", {})
            for i, combo in enumerate(self.all_combos, start=1):
                value = combo_values.get(f"combo_{i}")
                if value and combo.findText(value) != -1:
                    combo.setCurrentText(value)

            print("[SETTINGS] Loaded successfully")
        except Exception as e:
            print("[SETTINGS] Load error:", e)

    # ==========================
    # ARM / DISARM / MODES
    # ==========================
    def on_arm_clicked(self):
        print("[ARM] Arm button pressed")
        try:
            self.rov.arm()
        except Exception as e:
            print("[ARM] Arm error:", e)

    def on_disarm_clicked(self):
        print("[ARM] Disarm button pressed")
        try:
            self.rov.disarm()
        except Exception as e:
            print("[ARM] Disarm error:", e)

    def on_manual_clicked(self):
        print("[MODE] Manual button pressed")
        try:
            self.rov.manual_mode()
        except Exception as e:
            print("[MODE] Manual mode error:", e)

    def on_stabilize_clicked(self):
        print("[MODE] Stabilize button pressed")
        try:
            self.rov.stabilize_mode()
        except Exception as e:
            print("[MODE] Stabilize mode error:", e)

    def on_depth_hold_clicked(self):
        print("[MODE] Depth Hold button pressed")
        try:
            self.rov.depth_hold_mode()
        except Exception as e:
            print("[MODE] Depth Hold mode error:", e)

    # ==========================
    # CLOSE
    # ==========================
    def close_all_cams(self):
        print("[CAM] Closing all cameras...")
        for i, cam in enumerate(self.cameras):
            if cam is not None:
                try:
                    print(f"[CAM {i + 1}] Sending stop request")
                    cam.stop()
                except Exception as e:
                    print(f"[CAM {i + 1}] Stop error:", e)
                self.cameras[i] = None

            self.show_no_signal(self.cam_labels[i], i)
            if self.full_labels[i]:
                self.show_no_signal(self.full_labels[i], i)

        print("[CAM] All camera stop requests sent")

    def closeEvent(self, event):
        self.closing = True
        print("=" * 60)
        print("[APP] Closing application...")

        for timer_name in ["gc_timer", "move_timer", "telemetry_timer"]:
            if hasattr(self, timer_name):
                try:
                    getattr(self, timer_name).stop()
                    print(f"[TIMER] {timer_name} stopped")
                except Exception as e:
                    print(f"[TIMER] {timer_name} stop error:", e)

        self.close_all_cams()

        if hasattr(self, "joystick_manager"):
            try:
                self.joystick_manager.stop()
                print("[JOY] Joystick manager stopped")
            except Exception as e:
                print("[JOY] Stop error:", e)

        if hasattr(self, "rov"):
            try:
                self.rov.stop()
                print("[PIXHAWK] Pixhawk stopped")
            except Exception as e:
                print("[PIXHAWK] Stop error:", e)

        try:
            pygame.quit()
            print("[PYGAME] Quit successful")
        except Exception as e:
            print("[PYGAME] Quit error:", e)

        gc.collect()
        print("[APP] Closed cleanly")
        print("=" * 60)
        event.accept()


if __name__ == "__main__":
    print("[BOOT] Creating QApplication...")
    app = QApplication(sys.argv)

    print("[BOOT] Creating MainWindow...")
    win = MainWindow()

    print("[BOOT] Showing MainWindow...")
    win.show()

    print("[BOOT] Entering Qt event loop...")
    sys.exit(app.exec())