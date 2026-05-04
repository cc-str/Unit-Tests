from validate import Validate    # The code to test
import unittest   # The test framework

class Test_TestValidate(unittest.TestCase):
    def test_zip_happy(self):
        #HAPPY PATH
        self.assertTrue(Validate.zip("17701"))

    def test_zip_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")
            self.assertFalse(Validate.zip(str(line)))

    def test_minor_happy(self):

        good_vals = [1,2,10]

        for val in good_vals:
            self.assertTrue(Validate.minor(val))

    def test_minor_bad(self):
        f = open("blns.txt", "rb")

        for line in f:
            print(f"Attempting {line}")

            if line == "1":
                continue

            self.assertFalse(Validate.minor(str(line)))

    def test_email_happy(self):
        self.assertTrue(Validate.email("student@pct.edu"))

    def test_email_bad(self):
        f = open("blns.txt", "rb")
        for line in f:
            print(f"Attempting {line}")
            self.assertFalse(Validate.email(str(line)))
        f.close()

    def test_ip_happy(self):
        self.assertTrue(Validate.ip("192.168.1.1"))

    def test_ip_bad(self):
        self.assertFalse(Validate.ip("999.999.999.999"))
        self.assertFalse(Validate.ip("192.168.1"))       

        with open("blns.txt", "rb") as f:
            for line in f:
                self.assertFalse(Validate.ip(str(line)))

    def test_mac_happy(self):
        self.assertTrue(Validate.mac("00:1A:2B:3C:4D:5E"))

    def test_mac_bad(self):
        self.assertFalse(Validate.mac("00:1A:2B:3C:4D"))   
        self.assertFalse(Validate.mac("G0:1A:2B:3C:4D:5E"))
        with open("blns.txt", "rb") as f:
            for line in f:
                self.assertFalse(Validate.mac(str(line)))

    def test_md5_happy(self):
        # Example MD5 for "test"
        self.assertTrue(Validate.md5("098f6bcd4621d373cade4e832627b4f6"))

    def test_md5_bad(self):
        self.assertFalse(Validate.md5("098f6bcd4621d373cade4e832627b4f")) # 31 chars (too short)
        self.assertFalse(Validate.md5("098f6bcd4621d373cade4e832627b4fG")) # Non-hex
        with open("blns.txt", "rb") as f:
            for line in f:
                self.assertFalse(Validate.md5(str(line)))

    def test_is_lng_happy(self):
        #HAPPY PATH
        self.assertTrue(Validate.is_lng(-77.00))

    def test_is_lng_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")
        for line in f:
            print(f"Attempting {line}")
            self.assertFalse(Validate.is_lng(str(line)))
        f.close()

    def test_is_lat_happy(self):
        #HAPPY PATH
        self.assertTrue(Validate.is_lat(41.24))

    def test_is_lat_bad(self):
        #ABUSE
        f = open("blns.txt", "rb")
        for line in f:
            print(f"Attempting {line}")
            self.assertFalse(Validate.is_lat(str(line)))
        f.close()

if __name__ == '__main__':
    unittest.main()
