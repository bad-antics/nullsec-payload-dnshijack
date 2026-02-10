"""DNSHijack Engine"""
import json

class DNSHijackDetector:
    KNOWN_DNS={"8.8.8.8":"Google","8.8.4.4":"Google","1.1.1.1":"Cloudflare","1.0.0.1":"Cloudflare",
               "9.9.9.9":"Quad9","208.67.222.222":"OpenDNS","208.67.220.220":"OpenDNS"}
    
    def check_dns_server(self,dns_ip):
        if dns_ip in self.KNOWN_DNS:
            return {"ip":dns_ip,"provider":self.KNOWN_DNS[dns_ip],"trusted":True}
        return {"ip":dns_ip,"provider":"Unknown","trusted":False,"warning":"Potentially hijacked DNS"}
    
    def detect_hijack(self,expected_ip,actual_ip,domain):
        if expected_ip!=actual_ip:
            return {"hijacked":True,"domain":domain,"expected":expected_ip,"actual":actual_ip,"severity":"CRITICAL"}
        return {"hijacked":False,"domain":domain}
    
    def defense_recommendations(self):
        return ["Use DNS over HTTPS (DoH)","Use DNS over TLS (DoT)","Pin DNS servers","Monitor DNS responses",
                "Use DNSSEC validation","Avoid open resolvers"]
