"""Tests for checklist.py — run: python3 -m unittest discover -s tests -v"""

import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from checklist import validate  # noqa: E402

SAMPLE = json.loads((ROOT / "examples" / "sample-checklist.json").read_text(encoding="utf-8"))


class ValidateTests(unittest.TestCase):
    def test_sample_passes(self):
        self.assertEqual(validate(copy.deepcopy(SAMPLE)), [])

    def test_missing_step_fails(self):
        data = copy.deepcopy(SAMPLE)
        data["steps"]["test_amount_sent"] = False
        problems = validate(data)
        self.assertTrue(any("test_amount_sent" in p for p in problems))

    def test_private_key_shaped_value_refused(self):
        # Clearly fake all-zeros 64-hex string — must still be refused by shape.
        data = copy.deepcopy(SAMPLE)
        data["note"] = "0x" + "0" * 64
        problems = validate(data)
        self.assertTrue(any("private key" in p for p in problems))

    def test_other_key_material_refused(self):
        # Public test vectors only: Bitcoin wiki WIF example, BIP32 test
        # vector 1 master xprv, BIP39 all-"abandon" mnemonic.
        for value, kind in (
            ("5HueCGU8rMjxEXxiPuD5BDku4MkFqeZyd4dZ1jvhTVqvbTLvyTJ", "WIF"),
            ("key KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU73sVHnoWn here", "WIF"),
            ("xprv9s21ZrQH143K3QTDL4LXw2F7HEK3wJUD2nW2nRk4stbPy6cq3jPPqjiChkVvvNKmPGJxWUtg6LnF5kejMRNNU3TGtRBeJgk33yuGBxrMPHi", "xprv"),
            ("abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about", "seed phrase"),
        ):
            data = copy.deepcopy(SAMPLE)
            data["notes"] = {"backup": value}
            problems = validate(data)
            self.assertTrue(any("REFUSED" in p and kind in p for p in problems), value[:12])
            self.assertFalse(any(value in p for p in problems))  # never echoed

    def test_addresses_and_prose_not_refused(self):
        data = copy.deepcopy(SAMPLE)
        data["notes"] = ["bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq",
                         "1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2",
                         "card is in the safe at home and mom knows where it is",
                         "store it away from your phone in a dry cool place okay"]
        self.assertEqual(validate(data), [])

    def test_company_requires_second_approver(self):
        data = copy.deepcopy(SAMPLE)
        data["context"] = "company"
        problems = validate(data)
        self.assertTrue(any("company_second_approver_named" in p for p in problems))
        data["steps"]["company_second_approver_named"] = True
        self.assertEqual(validate(data), [])

    def test_unknown_step_flagged(self):
        data = copy.deepcopy(SAMPLE)
        data["steps"]["photographed_back_of_card"] = True
        problems = validate(data)
        self.assertTrue(any("unknown step" in p for p in problems))

    def test_cli_on_sample_exits_zero(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "checklist.py"),
             str(ROOT / "examples" / "sample-checklist.json")],
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("complete", result.stdout)


if __name__ == "__main__":
    unittest.main()
