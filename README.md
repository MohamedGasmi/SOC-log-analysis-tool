# SOC-log-analysis-tool

# 🛡️ SOC Log Analysis Tool

This repository contains Python scripts for **log analysis and incident detection**, designed for **SOC (Security Operations Center)** and **blue team** workflows.  
All tools are published for **educational and defensive purposes only**.

---

## 🔧 Tools

### 1. Failed Login Detector (`failed_login_detector.py`)
- Scans authentication logs for failed login attempts.  
- Extracts attacker IP addresses and shows the most common offenders.  
- Useful for quick brute-force detection during incident response.  

**Usage**:
```python failed_login_detector.py /var/log/auth.log```
