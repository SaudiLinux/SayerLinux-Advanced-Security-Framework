import asyncio
import random
from core.identity_spoofer import SayerIdentitySpoofer

class SayerDeceptionEngine:
    def __init__(self):
        self.spoofer = SayerIdentitySpoofer()
        self.legit_paths = [
            "/", "/contact", "/about", "/assets/style.css", 
            "/images/logo.png", "/favicon.ico", "/blog", "/news"
        ]

    async def generate_noise(self, session, base_url, count=50):
        """توليد ضجيج رقمي بطلبات سليمة لتشتيت انتباه الـ WAF"""
        tasks = []
        for _ in range(count):
            path = random.choice(self.legit_paths)
            target = f"{base_url.rstrip('/')}{path}"
            headers = self.spoofer.get_stealth_headers()
            
            # محاكاة طلبات سريعة لملفات ثابتة
            tasks.append(self._send_fake_request(session, target, headers))
        
        await asyncio.gather(*tasks)

    async def _send_fake_request(self, session, url, headers):
        try:
            async with session.get(url, headers=headers, timeout=5) as resp:
                await resp.text() # قراءة الاستجابة لإنهاء الطلب
        except:
            pass