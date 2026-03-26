import random
import time
from fake_useragent import UserAgent

class SayerIdentitySpoofer:
    def __init__(self):
        self.ua = UserAgent()
        self.proxies = [] # قائمة البروكسيات (يمكن تعبئتها تلقائياً)
        self.current_proxy = None
        # قائمة بالرؤوس (Headers) المزيفة لتجاوز الـ WAF
        self.spoofed_headers = [
            "X-Forwarded-For", "X-Originating-IP", "X-Remote-IP", 
            "X-Remote-Addr", "Client-IP", "X-Forwarded-Host"
        ]

    def get_stealth_headers(self):
        """توليد ترويسات متخفية تماماً وتزييف الـ IP"""
        fake_ip = ".".join(map(str, (random.randint(1, 255) for _ in range(4))))
        headers = {
            "User-Agent": self.ua.random,
            "Accept": "text/html,application/xhtml+xml,xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Connection": "keep-alive",
            "Referer": "https://www.google.com/",
            "DNT": "1", # Do Not Track
            "Upgrade-Insecure-Requests": "1"
        }
        # حقن IP مزيف في الترويسات لتضليل جدران الحماية
        spoof_header = random.choice(self.spoofed_headers)
        headers[spoof_header] = fake_ip
        return headers

    def get_proxy(self):
        """اختيار بروكسي عشوائي من القائمة (إذا توفرت)"""
        if self.proxies:
            self.current_proxy = random.choice(self.proxies)
            return {"http": self.current_proxy, "https": self.current_proxy}
        return None

    def add_latency(self):
        """إضافة تأخير زمني عشوائي لمحاكاة السلوك البشري"""
        delay = random.uniform(1.0, 3.5)
        time.sleep(delay)