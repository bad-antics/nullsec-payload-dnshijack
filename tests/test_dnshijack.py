import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_dnshijack.core import DNSHijackDetector

class TestDNS(unittest.TestCase):
    def test_trusted(self):
        d=DNSHijackDetector()
        r=d.check_dns_server("8.8.8.8")
        self.assertTrue(r["trusted"])
    def test_hijack(self):
        d=DNSHijackDetector()
        r=d.detect_hijack("1.2.3.4","5.6.7.8","example.com")
        self.assertTrue(r["hijacked"])

if __name__=="__main__": unittest.main()
