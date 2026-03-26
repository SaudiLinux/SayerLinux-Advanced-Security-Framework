from pymongo import MongoClient
from datetime import datetime
from utils.display import print_status

class SayerDatabase:
    def __init__(self, host='localhost', port=27017, db_name='SayerLinux_Intelligence'):
        """إعداد الاتصال بـ MongoDB وتنظيم المجموعات البرمجية"""
        try:
            self.client = MongoClient(host, port, serverSelectionTimeoutMS=2000)
            # التأكد من أن الخادم يعمل
            self.client.server_info() 
            self.db = self.client[db_name]
            
            # 1. مجموعة الأهداف (نطاقات .il المكتشفة)
            self.targets_col = self.db['targets']
            
            # 2. مجموعة الثغرات (نتائج الفحص الذكي والـ PoC)
            self.vulnerabilities_col = self.db['vulnerabilities']
            
            # 3. مجموعة الغنائم (البيانات المسربة والمستخرجة - NEW)
            self.leaks_col = self.db['leaks']
            
            # 4. سجل العمليات (Logs)
            self.logs_col = self.db['system_logs']
            
        except Exception as e:
            print_status(f"CRITICAL: MongoDB is not running! {e}", "crit")
            exit(1)

    def save_target_info(self, url, links_count, hidden_links):
        """حفظ وتحديث معلومات النطاق المكتشف (Upsert)"""
        target_doc = {
            "url": url,
            "discovery_date": datetime.now(),
            "endpoints_found": links_count,
            "hidden_paths": list(hidden_links),
            "status": "Analyzed"
        }
        # التحديث إذا كان موجوداً أو الإدخال إذا كان جديداً
        self.targets_col.update_one({"url": url}, {"$set": target_doc}, upsert=True)

    def save_vulnerability(self, vuln_data):
        """حفظ تفاصيل الثغرة المكتشفة مع كود الاستغلال وصورة الإثبات"""
        vuln_doc = {
            "target_url": vuln_data['url'],
            "type": vuln_data['type'],
            "severity": vuln_data['severity'],
            "poc": vuln_data['poc'],
            "screenshot": vuln_data.get('screenshot', ''),
            "status": "Pending Exploitation",
            "discovery_time": datetime.now()
        }
        return self.vulnerabilities_col.insert_one(vuln_doc).inserted_id

    def save_leak(self, target_url, leaked_content, vuln_type="SQL_Injection"):
        """حفظ 'الغنائم' المسربة من قواعد البيانات (Database Dumps)"""
        leak_doc = {
            "target_url": target_url,
            "vuln_source": vuln_type,
            "extracted_data": leaked_content, # يحتوي على أسماء الجداول والبيانات
            "exfiltration_date": datetime.now(),
            "classification": "SENSITIVE_LEAK"
        }
        print_status(f"Saving exfiltrated data from {target_url} to Leaks Vault.", "success")
        return self.leaks_col.insert_one(leak_doc)

    def get_all_leaks(self):
        """استرجاع كافة البيانات المسربة لعرضها في لوحة التحكم"""
        return list(self.leaks_col.find().sort("exfiltration_date", -1))

    def log_action(self, action_type, message):
        """سجل داخلي لعمليات النظام (Auditing)"""
        self.logs_col.insert_one({
            "type": action_type,
            "message": message,
            "timestamp": datetime.now()
        })