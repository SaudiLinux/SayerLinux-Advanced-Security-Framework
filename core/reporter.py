from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime
import asyncio
from playwright.async_api import async_playwright

class SayerReportEngine:
    def __init__(self, filename="SayerLinux_Vulnerability_Report.pdf"):
        self.filename = filename
        self.vulnerabilities = []

    async def capture_screenshot(self, url, output_path):
        """التقاط صورة للموقع المصاب كإثبات (PoC Screenshot)"""
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            try:
                await page.goto(url, timeout=30000)
                await page.screenshot(path=output_path)
            except:
                pass
            await browser.close()

    def add_finding(self, vuln_data):
        self.vulnerabilities.append(vuln_data)

    def generate_pdf(self):
        """توليد ملف الـ PDF النهائي بتنسيق احترافي"""
        c = canvas.Canvas(self.filename, pagesize=letter)
        width, height = letter

        # الهيدر والشعار
        c.setFont("Helvetica-Bold", 22)
        c.setStrokeColor(colors.red)
        c.drawString(50, height - 50, "SAYERLINUX SECURITY REPORT")
        
        c.setFont("Helvetica", 12)
        c.drawString(50, height - 70, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        c.drawString(50, height - 85, "Developer: SayerLinux | mailto:SayerLinux1@gmail.com")
        c.line(50, height - 95, 550, height - 95)

        y_position = height - 130
        for vuln in self.vulnerabilities:
            if y_position < 150: # إنشاء صفحة جديدة إذا انتهت المساحة
                c.showPage()
                y_position = height - 50

            c.setFont("Helvetica-Bold", 14)
            c.setFillColor(colors.red if vuln['severity'] == "CRITICAL" else colors.orange)
            c.drawString(50, y_position, f"[*] VULNERABILITY: {vuln['type']}")
            
            c.setFont("Helvetica", 12)
            c.setFillColor(colors.black)
            y_position -= 20
            c.drawString(60, y_position, f"Severity: {vuln['severity']}")
            y_position -= 20
            c.drawString(60, y_position, f"Target URL: {vuln['url']}")
            y_position -= 20
            c.drawString(60, y_position, f"PoC: {vuln['poc']}")
            
            y_position -= 40 # مسافة بين الثغرات
            
        c.save()
        print(f"\n[+] Professional PDF Report Generated: {self.filename}")