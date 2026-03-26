import asyncio
import aiohttp
from datetime import datetime

# استيراد كافة المحركات والوحدات البرمجية المتطورة
from utils.display import LOGO, print_status
from core.database import SayerDatabase
from core.crawler import SayerCrawler
from core.vulnerability_engine import SayerIntelligenceEngine
from core.identity_spoofer import SayerIdentitySpoofer
from core.deception_engine import SayerDeceptionEngine # المحرك الجديد للتمويه
from core.exploit_engine import SayerExploitEngine

class SayerLinuxFramework:
    def __init__(self, targets):
        self.targets = targets
        self.db = SayerDatabase()
        self.spoofer = SayerIdentitySpoofer()
        self.deception = SayerDeceptionEngine() # تفعيل نظام التمويه والضجيج
        self.intel = SayerIntelligenceEngine()
        self.exploit_manager = SayerExploitEngine()
        self.max_scan_depth = 50  # عمق المسح لكل نطاق

    async def scan_with_deception(self, session, url):
        """فحص الرابط تحت غطاء من الضجيج الرقمي والترويسات المتخفية"""
        # 1. توليد ترويسات شبحية وتزييف IP فريد لهذا الطلب
        stealth_headers = self.spoofer.get_stealth_headers()
        
        # 2. إضافة تأخير زمني بشري (Human Latency) لكسر الأنماط الآلية
        await asyncio.sleep(self.spoofer.add_latency_async())

        try:
            # 3. تشغيل محرك الذكاء الاصطناعي للفحص العميق (Vulnerability Discovery)
            findings = await self.intel.analyze_behavior(session, url, stealth_headers)
            
            for vuln in findings:
                print_status(f"DECEPTION SUCCESS: Vulnerability '{vuln['type']}' found at {url}", "crit")
                
                # 4. حفظ الثغرة في MongoDB مع وسم وضع التمويه
                self.db.save_vulnerability({
                    "url": url,
                    "type": vuln['type'],
                    "severity": vuln['severity'],
                    "poc": vuln['poc'],
                    "deception_active": True
                })
        except Exception as e:
            self.db.log_action("SCAN_EXCEPTION", f"Target {url} analysis failed: {str(e)}")

    async def process_target_lifecycle(self, session, base_url):
        """دورة حياة الاستهداف المنسقة: تمويه -> زحف شبحي -> فحص ذكي"""
        print_status(f"Initiating Targeted Reconnaissance on: {base_url}", "info")
        
        # المرحلة 1: التمويه (Deception Phase)
        # إرسال 30 طلب وهمي لملفات سليمة لتضليل الـ WAF والـ IDS قبل البدء
        print_status(f"Flooding {base_url} with decoy traffic...", "info")
        await self.deception.generate_noise(session, base_url, count=30)
        
        # المرحلة 2: الزحف الشبحي (Stealth Crawling)
        crawler = SayerCrawler(base_url)
        crawler_headers = self.spoofer.get_stealth_headers()

        try:
            async with session.get(base_url, headers=crawler_headers, timeout=20) as resp:
                html = await resp.text()
                all_links = crawler.extract_links(base_url, html)
                
                print_status(f"Exposed {len(all_links)} internal endpoints while shielded.", "success")
                
                # تخزين معلومات الموقع والأهداف المكتشفة
                self.db.save_target_info(base_url, len(all_links), crawler.hidden_links)

                # المرحلة 3: الفحص الذكي المتزامن (Concurrent Scanning)
                # فحص الروابط المكتشفة مع تغيير الهوية لكل رابط لضمان عدم الحظر
                scan_tasks = [self.scan_with_deception(session, link) for link in all_links[:self.max_scan_depth]]
                await asyncio.gather(*scan_tasks)

        except Exception as e:
            print_status(f"Target {base_url} is heavily shielded or inaccessible.", "warn")

    async def start_framework(self):
        """تشغيل 'الوحش البرمجي' في وضع الهجوم المموه والشامل"""
        print(LOGO)
        print_status(f"SayerLinux GHOST & DECEPTION FRAMEWORK Active at {datetime.now().strftime('%H:%M:%S')}", "success")
        
        # تصفية النطاقات المستهدفة (نطاق .il فقط)
        israeli_targets = [t for t in self.targets if ".il" in t]
        
        if not israeli_targets:
            print_status("Zero targets found in the specified .il scope!", "warn")
            return

        async with aiohttp.ClientSession() as session:
            # معالجة المواقع واحداً تلو الآخر لضمان استقرار نظام التخفي والتمويه
            for target in israeli_targets:
                await self.process_target_lifecycle(session, target)

        print_status("Strategic Operation Completed. View findings in Command Dashboard.", "success")

if __name__ == "__main__":
    # قائمة الأهداف الكبرى (نطاقات استراتيجية)
    target_scope = [
        "https://gov.il",
        "https://israelpost.co.il",
        "https://mfa.gov.il"
    ]

    engine = SayerLinuxFramework(target_scope)
    try:
        asyncio.run(engine.start_framework())
    except KeyboardInterrupt:
        print_status("ABORT SIGNAL: Purging memory traces and shutting down.", "crit")