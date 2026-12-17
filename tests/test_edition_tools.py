"""Synthetic tests: these fixtures are not published artwork or visual approval."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from render_edition_case import file_within, load_case
from verify_edition import verify

class EditionTests(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.assets = self.root / "assets/edition-5"
        self.assets.mkdir(parents=True)
        self.manifest = "examples/edition-5.json"
        (self.root / "examples").mkdir()
        shas = {}
        for role, size in [("source",(540,720)),("overview",(1200,1600)),("detail",(1200,1600)),("pair",(1344,912))]:
            image = self.assets / f"01-{role}.jpg"
            Image.new("RGB",size,(252,140,98)).save(image,"JPEG")
            shas[role] = hashlib.sha256(image.read_bytes()).hexdigest()
        self.case = {"id":"01","title":"测试","caption":"仅为测试","crop":[.3,.2,.3,.3],
                     "source_px":[540,720],"source_url":"https://example.com/source","sha256":shas}
        self.write_manifest()
    def write_manifest(self):
        (self.root/self.manifest).write_text(json.dumps({"asset_dir":"assets/edition-5","items":[self.case]}))
    def test_successful_inventory(self):
        verify(self.root,self.manifest,1)
        source, case = load_case(self.root,self.manifest,"01")
        self.assertEqual(source.name,"01-source.jpg")
        self.assertEqual(case,self.case)
    def test_tamper(self):
        (self.assets/"01-source.jpg").write_bytes(b"new bytes")
        with self.assertRaisesRegex(ValueError,"checksum|Checksum"):
            verify(self.root,self.manifest,1)
        with self.assertRaisesRegex(ValueError,"checksum"):
            load_case(self.root,self.manifest,"01")
    def test_crop_out_of_bounds(self):
        self.case["crop"] = [.9,.9,.4,.4]
        self.write_manifest()
        with self.assertRaisesRegex(ValueError,"crop|Crop"):
            verify(self.root,self.manifest,1)
        with self.assertRaisesRegex(ValueError,"crop|Crop"):
            load_case(self.root,self.manifest,"01")
    def test_inadequate_crop(self):
        self.case["crop"] = [.5,.5,.001,.001]
        self.write_manifest()
        with self.assertRaisesRegex(ValueError,"too small"):
            verify(self.root,self.manifest,1)
    def test_source_escape(self):
        for unsafe in ["../secrets", "/etc/passwd"]:
            with self.assertRaises(ValueError):
                file_within(self.root,unsafe)
    def test_wrong_dimensions_even_if_rehashed(self):
        file=self.assets/"01-detail.jpg"
        Image.new("RGB",(300,400)).save(file,"JPEG")
        self.case["sha256"]["detail"] = hashlib.sha256(file.read_bytes()).hexdigest()
        self.write_manifest()
        with self.assertRaisesRegex(ValueError,"Wrong dimensions"):
            verify(self.root,self.manifest,1)

if __name__=="__main__":
    unittest.main()
