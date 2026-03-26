import re
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup

class SayerCrawler:
    def __init__(self, domain):
        self.domain = domain
        self.visited_urls = set()
        self.hidden_links = set()
        # أنماط لاكتشاف الملفات الحساسة والمسارات المخفية
        self.sensitive_patterns = [
            r"config", r"admin", r"backup", r"v1/api", r"\.env", r"\.git", r"phpinfo"
        ]

    def extract_links(self, base_url, html_content):
        """استخراج كافة الروابط والمسارات من الصفحة"""
        soup = BeautifulSoup(html_content, 'html.parser')
        found_on_page = []

        # 1. استخراج الروابط من وسم <a>
        for anchor in soup.find_all('a', href=True):
            link = urljoin(base_url, anchor['href'])
            if self._is_internal(link):
                found_on_page.append(link)

        # 2. استخراج المسارات من ملفات JavaScript (غالباً ما تحتوي على API Endpoints مخفية)
        js_endpoints = re.findall(r"['\"](/[a-zA-Z0-9_\-/]+)['\"]", html_content)
        for ep in js_endpoints:
            full_url = urljoin(base_url, ep)
            found_on_page.append(full_url)

        # 3. البحث عن أنماط حساسة في الروابط المكتشفة
        for link in found_on_page:
            for pattern in self.sensitive_patterns:
                if re.search(pattern, link, re.IGNORECASE):
                    self.hidden_links.add(link)

        return list(set(found_on_page))

    def _is_internal(self, url):
        """التأكد من أن الرابط ينتمي لنفس الموقع وليس رابطاً خارجياً"""
        return urlparse(url).netloc == urlparse(self.domain).netloc