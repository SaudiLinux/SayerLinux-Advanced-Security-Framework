from flask import Flask, render_template, request, jsonify
from core.database import SayerDatabase
from core.exploit_engine import SayerExploitEngine
from bson.objectid import ObjectId
import asyncio

app = Flask(__name__)

# تهيئة المحركات البرمجية
db = SayerDatabase()
exploit_engine = SayerExploitEngine()

# معلومات النظام البرمجي لـ SayerLinux
SYSTEM_INFO = {
    "developer": "SayerLinux",
    "email": "mailto:SayerLinux1@gmail.com",
    "version": "5.0 - Ultimate Exploitation Edition",
    "status": "C&C Server Online"
}

@app.route('/')
def index():
    """عرض الإحصائيات الحية وآخر الاكتشافات"""
    stats = {
        "total_targets": db.targets_col.count_documents({}),
        "total_vulns": db.vulnerabilities_col.count_documents({}),
        "critical_count": db.vulnerabilities_col.count_documents({"severity": "CRITICAL"}),
        "high_count": db.vulnerabilities_col.count_documents({"severity": "HIGH"})
    }
    # جلب آخر 15 ثغرة مكتشفة مرتبة حسب الوقت
    recent_vulns = list(db.vulnerabilities_col.find().sort("discovery_time", -1).limit(15))
    return render_template('index.html', stats=stats, vulns=recent_vulns, info=SYSTEM_INFO)

@app.route('/search')
def search():
    """محرك بحث ذكي في الأهداف المصابة بالثغرات"""
    query = request.args.get('q', '')
    results = list(db.vulnerabilities_col.find({
        "$or": [
            {"target_url": {"$regex": query, "$options": "i"}},
            {"type": {"$regex": query, "$options": "i"}},
            {"severity": {"$regex": query, "$options": "i"}}
        ]
    }))
    return render_template('index.html', vulns=results, query=query, stats={}, info=SYSTEM_INFO)

@app.route('/api/exploit/<vuln_id>', methods=['POST'])
async def trigger_exploit(vuln_id):
    """رابط برمجي لتنفيذ الاستغلال التلقائي (One-Click Exploit)"""
    try:
        # البحث عن بيانات الثغرة في MongoDB
        vuln = db.vulnerabilities_col.find_one({"_id": ObjectId(vuln_id)})
        
        if not vuln:
            return jsonify({"status": "error", "message": "Target not found in database"}), 404

        print(f"[*] SayerLinux: Launching attack on {vuln['target_url']}...")
        
        # تشغيل محرك الاستغلال الذكي (Exploit Engine)
        result = await exploit_engine.run_exploit(
            vuln_type=vuln['type'],
            target_url=vuln['target_url'],
            poc_command=vuln['poc']
        )

        # تحديث حالة الثغرة في قاعدة البيانات بعد الاستغلال
        db.vulnerabilities_col.update_one(
            {"_id": ObjectId(vuln_id)},
            {"$set": {"last_exploit_result": result, "status": "Exploited"}}
        )

        return jsonify({
            "status": "success",
            "type": vuln['type'],
            "output": result
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print(f"""
    #######################################################
    #        SAYERLINUX C&C DASHBOARD IS STARTING         #
    #        URL: http://127.0.0.1:5000                   #
    #        DEVELOPER: {SYSTEM_INFO['developer']}                  #
    #######################################################
    """)
    # تشغيل الخادم (Debug Mode للمساعدة في التطوير)
    app.run(debug=True, port=5000)