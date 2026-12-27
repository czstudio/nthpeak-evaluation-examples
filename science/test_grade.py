import subprocess,sys,tempfile,unittest,json
from pathlib import Path
from grade import grade

class Calibration(unittest.TestCase):
    def test_controls(self):
        for value,expected in [('1.632993','pass'), ('2','outside_tolerance'),
            ('0.001632993','outside_tolerance'),('1.63199316','outside_tolerance'),
            ('1.63199317','pass'),('1.63399316','pass'),('1.63399317','outside_tolerance'),
            ('true','expected_number'),('"1.633"','expected_number'),('NaN','nonfinite'),
            ('null','expected_number'),('1e99999','outside_tolerance')]:
            with self.subTest(value=value):
                self.assertEqual(grade('{"sd_ms":'+value+'}'),expected)
    def test_structure(self):
        for raw,why in [('{"sd_ms":2,"sd_ms":1.633}','duplicate_field'),
                        ('{"sd_ms":1.633,"x":3}','expected_sd_ms_only'),
                        ('[]','expected_sd_ms_only'),('','invalid_json')]:
            self.assertEqual(grade(raw),why)
    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'result.json'
            for raw,why in [(None,'unreadable_file'),(b'\xff','invalid_utf8'),
                            (b' '*4097,'too_large'),(b'{"sd_ms":1.633}','pass')]:
                if raw is not None:p.write_bytes(raw)
                r=subprocess.run([sys.executable,str(Path(__file__).with_name('grade.py')),str(p)],capture_output=True)
                self.assertEqual(r.returncode,0 if why=='pass' else 1)
                self.assertEqual(json.loads(r.stdout)['reason'],why)
if __name__=='__main__':
    unittest.main()
