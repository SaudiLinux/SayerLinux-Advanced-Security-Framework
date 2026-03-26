from celery import Celery
import asyncio
# استيراد محركاتك السابقة
from core.vulnerability_engine import SayerIntelligenceEngine
from core.stealth import StealthEngine
import aiohttp

# إعداد Celery مع Redis كوسيط
app = Celery('sayer_tasks', broker='redis://localhost:6379/0', backend='redis://localhost:6379/0')

@app.task(name="sayer_linux.deep_scan_task")
def distributed_scan(url):
    """مهمة فحص يتم تنفيذها بشكل مستقل على أي Worker"""
    # تحويل الكود غير المتزامن (Async) ليعمل داخل Celery (Sync Wrapper)
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(_run_scan(url))

async def _run_scan(url):
    intel = SayerIntelligenceEngine()
    stealth = StealthEngine()
    
    async with aiohttp.ClientSession() as session:
        headers = stealth.get_dynamic_headers()
        findings = await intel.analyze_behavior(session, url, headers)
        return findings