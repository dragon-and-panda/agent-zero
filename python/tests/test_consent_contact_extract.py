import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = (
    REPO_ROOT
    / "instruments"
    / "custom"
    / "consent_contact_extract"
    / "consent_contact_extract.py"
)


class TestConsentContactExtract(unittest.TestCase):
    def test_filters_to_consented_authorized_allowed_contacts(self):
        records = [
            {
                "email": "ada@example.com",
                "consent": True,
                "source": "first_party",
                "owner_authorized": True,
            },
            {
                "email": "grace@example.com",
                "consent": True,
                "source": "opt_in",
                "owner_authorized": True,
            },
            {
                "email": "skip@example.net",
                "consent": True,
                "source": "licensed",
                "owner_authorized": True,
            },
            {
                "email": "noconsent@example.com",
                "consent": False,
                "source": "first_party",
                "owner_authorized": True,
            },
            {
                "email": "scraped@example.com",
                "consent": True,
                "source": "scraped",
                "owner_authorized": True,
            },
        ]

        with tempfile.TemporaryDirectory() as tmp_dir:
            tmp_path = Path(tmp_dir)
            input_path = tmp_path / "contacts.json"
            output_path = tmp_path / "consented.json"
            input_path.write_text(json.dumps(records), encoding="utf-8")

            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT_PATH),
                    "--input",
                    str(input_path),
                    "--output",
                    str(output_path),
                    "--owner-authorized",
                    "--allowed-domains",
                    "example.com",
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            payload = json.loads(output_path.read_text(encoding="utf-8"))

        self.assertEqual(result.returncode, 0)
        self.assertEqual(payload["accepted_count"], 2)
        self.assertEqual(
            [contact["email"] for contact in payload["contacts"]],
            ["ada@example.com", "grace@example.com"],
        )
        self.assertEqual(payload["rejected_count"], 3)
        rejection_reasons = {item["reason"] for item in payload["rejected"]}
        self.assertIn("domain example.net not in allowlist", rejection_reasons)
        self.assertIn("missing consent", rejection_reasons)
        self.assertIn("disallowed source: scraped", rejection_reasons)


if __name__ == "__main__":
    unittest.main()
