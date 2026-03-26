import random
from fake_useragent import UserAgent

class StealthEngine:
    def __init__(self):
        self.ua = UserAgent()
        # تقنيات لتجاوز جدران الحماية (WAF)
        self.bypass_headers = [
            "X-Forwarded-For", "X-Originating-IP", "X-Remote-IP", "X-Remote-Addr"
        ]

    def get_dynamic_headers(self):
        """توليد رؤوس طلبات متغيرة باستمرار لتجنب كشف الهوية"""
        fake_ip = ".".join(map(str, (random.randint(1, 255) for _ in range(4))))
        headers = {
            "User-Agent": self.ua.random,
            "Accept": "text/html,application/xhtml+xml,xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        }
        # إضافة ترويسات تزييف العنوان (IP Spoofing)
        headers[random.choice(self.bypass_headers)] = fake_ip
        return headers