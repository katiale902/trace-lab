import unittest
import hashlib
from elf_header import fixture, inspect_header

class HeaderTests(unittest.TestCase):
    def test_formats(self):
        for bits in (32, 64):
            for order in ("little", "big"):
                with self.subTest(bits=bits, order=order):
                    data = fixture(bits, order)
                    result = inspect_header(data)
                    self.assertEqual((result["bits"], result["byte_order"]), (bits, order))
                    self.assertEqual(result["header_size"], len(data))
                    self.assertEqual(result["machine"], 3 if bits == 32 else 62)
                    self.assertEqual(result["sha256"], hashlib.sha256(data).hexdigest())
    def test_magic_and_identification(self):
        original = fixture()
        for index in (0,4,5,6):
            data = bytearray(original)
            data[index] = 0
            with self.assertRaises(ValueError):
                inspect_header(bytes(data))
    def test_truncated(self):
        for length in (0,15,16,63):
            with self.assertRaises(ValueError):
                inspect_header(fixture()[:length])
    def test_declared_size(self):
        data = bytearray(fixture())
        data[52] = 0
        with self.assertRaises(ValueError):
            inspect_header(bytes(data))
    def test_version(self):
        data = bytearray(fixture())
        data[20] = 2
        with self.assertRaises(ValueError):
            inspect_header(bytes(data))
    def test_bound(self):
        with self.assertRaises(ValueError):
            inspect_header(fixture() + bytes(4096))
