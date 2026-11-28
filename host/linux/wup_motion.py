# SPDX-License-Identifier: GPL-3.0-or-later
import errno
import select
import struct
import time

from evdev import InputDevice, list_devices

from wup_dualsense import dualsense, uhid
from wup_gamepad import Gamepad, PadInput


def motion_report(state, xbox_positions, sequence, timestamp):
    def axis(value):
        return round((Gamepad.stick(value) + 32767) * 255 / 65534)

    buttons = state.buttons
    report = dualsense.DualSenseState(
        lx=axis(state.lx), ly=axis(-state.ly), rx=axis(state.rx), ry=axis(-state.ry),
        l2=255 if buttons & 0x80 else 0, r2=255 if buttons & 0x40 else 0,
        dpad_x=int(bool(buttons & 0x400)) - int(bool(buttons & 0x800)),
        dpad_y=int(bool(buttons & 0x100)) - int(bool(buttons & 0x200)))
    face = ("circle", "cross", "triangle", "square") if xbox_positions else (
        "cross", "circle", "square", "triangle")
    mapping = (*zip((0x8000, 0x4000, 0x2000, 0x1000), face),
               (0x20, "l1"), (0x10, "r1"), (8, "options"), (4, "create"),
               (2, "ps"), (0x10000, "l3"), (0x20000, "r3"))
    report.buttons.update(name for mask, name in mapping if buttons & mask)
    packed = bytearray(report.pack(sequence))
    roll, yaw, pitch = state.gyro
    x, y, z = state.accel
    # Convert the Wii U's signed 24-bit samples to HID's signed 16-bit range.
    gyro = [max(-32768, min(32767, round(value / 256))) for value in (pitch, roll, -yaw)]
    accel = [max(-32768, min(32767, value)) for value in (x, y, -z)]
    struct.pack_into("<6hI", packed, 16, *gyro, *accel, timestamp)
    return packed


class MotionGamepad:
    def __init__(self, xbox_positions):
        self.xbox_positions = xbox_positions
        self.sequence = 0
        self.origin = time.monotonic_ns()
        self.last_report = 0
        self.vibrating = False
        self.hid = dualsense.make_uhid_device()
        try:
            self.hid.create()
            deadline = time.monotonic() + 4
            while not self.hid.started:
                remaining = deadline - time.monotonic()
                if remaining <= 0 or not select.select([self.hid], [], [], remaining)[0]:
                    raise OSError(errno.ETIMEDOUT, "DualSense HID device did not start")
                self.handle_event()
        except OSError:
            self.hid.close()
            raise

    def set_xbox_positions(self, xbox_positions):
        self.xbox_positions = xbox_positions

    def event_path(self):
        for path in list_devices():
            try:
                device = InputDevice(path)
                try:
                    if device.uniq == self.hid.uniq and device.name == dualsense.NAME:
                        return path
                finally:
                    device.close()
            except OSError:
                continue
        return None

    def report(self, state):
        now = time.monotonic_ns()
        if now - self.last_report < 5_000_000:
            return
        timestamp = ((now - self.origin) * 3 // 1000) & 0xffffffff
        self.hid.send_input(motion_report(state, self.xbox_positions, self.sequence, timestamp))
        self.sequence += 1
        self.last_report = now

    def handle_event(self):
        event = self.hid.read_event()
        dualsense.handle_uhid_event(self.hid, event)
        data = event.data
        if event.type == uhid.UHID_OUTPUT and len(data) >= 5 and data[0] == 2:
            if data[1] & 1 or (len(data) > 39 and data[39] & 4):
                self.vibrating = bool(data[3] or data[4])

    def rumble(self, now):
        for _ in range(32):
            if not select.select([self.hid], [], [], 0)[0]:
                break
            self.handle_event()
        return self.vibrating

    def close(self):
        try:
            self.last_report = 0
            self.report(PadInput())
        finally:
            self.hid.close()
