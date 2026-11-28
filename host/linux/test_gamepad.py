import os
import select
import struct
import unittest
from contextlib import closing
from unittest.mock import patch

from evdev import InputDevice, ecodes as e
from wup_gamepad import Gamepad, PadInput
from wup_motion import MotionGamepad, motion_report


class MotionTest(unittest.TestCase):
    def test_dualsense_motion_report(self):
        sample = PadInput(buttons=0x4000 | 0x80, lx=1100)
        sample.gyro[:] = (256, 512, 768)
        sample.accel[:] = (200, -400, -8192)
        report = motion_report(sample, True, 3, 42)
        self.assertEqual(len(report), 64)
        self.assertEqual(tuple(report[:10]), (1, 255, 128, 128, 128, 255, 0, 3, 0x28, 4))
        self.assertEqual(struct.unpack_from("<6hI", report, 16), (3, 1, -2, 200, -400, 8192, 42))
        self.assertEqual(motion_report(sample, False, 3, 42)[8], 0x48)

    @unittest.skipUnless(os.access("/dev/uhid", os.W_OK), "kernel uhid unavailable")
    def test_kernel_dualsense_starts(self):
        with closing(MotionGamepad(True)) as controller:
            controller.report(PadInput(buttons=0x4000))
            controller.rumble(0)


class MappingTest(unittest.TestCase):
    @patch("wup_gamepad.UInput")
    def test_xbox_abxy_positions(self, uinput):
        controller = Gamepad(xbox_positions=True)
        for mask, code in ((0x4000, e.BTN_SOUTH), (0x8000, e.BTN_EAST),
                           (0x1000, e.BTN_WEST), (0x2000, e.BTN_NORTH)):
            with self.subTest(button=mask):
                uinput.return_value.write.reset_mock()
                controller.report(PadInput(buttons=mask))
                uinput.return_value.write.assert_called_once_with(e.EV_KEY, code, 1)
                controller.report(PadInput())

    @patch("wup_gamepad.UInput")
    def test_mapping_and_neutral(self, uinput):
        controller = Gamepad(xbox_positions=True)
        device = uinput.return_value
        controller.report(PadInput(buttons=0x4000 | 0x200 | 0x80 | 0x10000, ly=1100, rx=-2000))
        for event in [(e.EV_KEY, e.BTN_SOUTH, 1), (e.EV_KEY, e.BTN_THUMBL, 1),
                      (e.EV_ABS, e.ABS_HAT0Y, -1), (e.EV_ABS, e.ABS_Z, 255),
                      (e.EV_ABS, e.ABS_Y, -32767), (e.EV_ABS, e.ABS_RX, -32767)]:
            device.write.assert_any_call(*event)
        count = device.write.call_count
        controller.report(PadInput(buttons=0x4000 | 0x200 | 0x80 | 0x10000, ly=1100, rx=-2000))
        self.assertEqual(count, device.write.call_count)
        controller.close()
        device.write.assert_any_call(e.EV_KEY, e.BTN_SOUTH, 0)
        device.write.assert_any_call(e.EV_ABS, e.ABS_Z, 0)
        device.close.assert_called_once()

    @patch("wup_gamepad.UInput")
    def test_printed_letters(self, uinput):
        controller = Gamepad(xbox_positions=False)
        controller.report(PadInput(buttons=0x8000))
        uinput.return_value.write.assert_called_once_with(e.EV_KEY, e.BTN_SOUTH, 1)

    @patch("wup_gamepad.UInput")
    def test_layout_change_releases_previous_button(self, uinput):
        controller = Gamepad(xbox_positions=False)
        held = PadInput(buttons=0x8000)
        controller.report(held)
        controller.set_xbox_positions(True)
        controller.report(held)
        uinput.return_value.write.assert_any_call(e.EV_KEY, e.BTN_SOUTH, 0)
        uinput.return_value.write.assert_any_call(e.EV_KEY, e.BTN_EAST, 1)
        uinput.assert_called_once()

    @unittest.skipUnless(os.access("/dev/uinput", os.W_OK), "kernel uinput unavailable")
    def test_kernel_device(self):
        controller = Gamepad(xbox_positions=True)
        try:
            with closing(InputDevice(controller.device.device.path)) as reader:
                controller.report(PadInput(buttons=0x4000, lx=1100))
                self.assertTrue(select.select([reader.fd], [], [], 2)[0])
                events = {(event.type, event.code, event.value) for event in reader.read()}
                self.assertIn((e.EV_KEY, e.BTN_SOUTH, 1), events)
                self.assertIn((e.EV_ABS, e.ABS_X, 32767), events)
        finally:
            controller.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
