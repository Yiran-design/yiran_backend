import re
from datetime import datetime, timedelta

# 定义 SRR 表格字段结构
SRR_FIELDS = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J",
    "K", "L", "M", "N", "O1", "O2", "P", "Q"
]

def empty_result():
    return {key: "" for key in SRR_FIELDS}

# 解析 1823 TXT 文件
def parse_1823_txt(text: str) -> dict:
    result = empty_result()

    match_date = re.search(r"Case Creation Date\s*:\s*(\d{4}-\d{2}-\d{2})", text)
    if match_date:
        result["A"] = match_date.group(1)
        date_obj = datetime.strptime(result["A"], "%Y-%m-%d")
        result["K"] = (date_obj + timedelta(days=10)).strftime("%Y-%m-%d")
        result["L"] = re.search(r"Interim Reply\s*:\s*(\d{4}-\d{2}-\d{2})", text).group(1) if "Interim Reply" in text else ""
        result["M"] = re.search(r"Final Reply\s*:\s*(\d{4}-\d{2}-\d{2})", text).group(1) if "Final Reply" in text else ""
        result["N"] = (date_obj + timedelta(days=12)).strftime("%Y-%m-%d")
        result["O1"] = result["O2"] = result["A"]

    result["B"] = "1823"
    result["C"] = re.search(r"1823 CASE\s*:\s*(\S+)", text).group(1) if "1823 CASE" in text else ""
    result["D"] = "General"
    result["E"] = result["F"] = "NA" if "REFUSE to leave contact" in text else ""
    result["G"] = re.search(r"斜坡編號為(\S+)", text).group(1) if "斜坡編號為" in text else ""
    result["H"] = "赤柱連合道" if "赤柱連合道" in text else ""
    if "停車場" in text:
        result["H"] += " 停車場"
    result["I"] = "樹枝突出導致車輛損毀" if "樹枝" in text and "損毀" in text else ""
    result["J"] = "樹木"
    result["P"] = str(len(re.findall(r"\.jpg", text)))
    match_detail = re.search(r"Details:\s*(.+?)Additional Information:", text, re.DOTALL)
    if match_detail:
        result["Q"] = match_detail.group(1).strip().replace("\r", "").replace("\n", " ")
    return result

# 解析 1823 邮件内容
def parse_email_txt(text: str) -> dict:
    result = empty_result()
    result["B"] = "1823-email"
    result["C"] = re.search(r"<CASE>:\s*(\S+)", text).group(1) if "<CASE>" in text else ""
    result["Q"] = text[:500]
    return result

# 解析 TMO PDF 文本
def parse_tmo_pdf(text: str) -> dict:
    result = empty_result()
    result["B"] = "TMO"
    match_date = re.search(r"Date of Referral\s*[:：]?\s*(\d{1,2} \w+ \d{4})", text)
    if match_date:
        result["A"] = datetime.strptime(match_date.group(1), "%d %B %Y").strftime("%Y-%m-%d")
        date_obj = datetime.strptime(result["A"], "%Y-%m-%d")
        result["K"] = (date_obj + timedelta(days=10)).strftime("%Y-%m-%d")
        result["N"] = (date_obj + timedelta(days=12)).strftime("%Y-%m-%d")
        result["O1"] = result["O2"] = result["A"]
    result["C"] = re.search(r"TMO Ref.\s*[:：]?\s*(\S+)", text).group(1) if "TMO Ref." in text else ""
    result["F"] = re.search(r"Contact\s*[:：]?\s*(\d{4} \d{4})", text).group(1) if "Contact" in text else ""
    result["G"] = re.search(r"form2-(\S+)", text).group(1) if "form2-" in text else ""
    result["H"] = re.search(r"District\s*[:：]?\s*(\w+)", text).group(1) if "District" in text else ""
    result["I"] = "Tree risk assessment inconsistency" if "Target Assessment" in text else ""
    result["J"] = "樹木"
    result["Q"] = text[:500]
    return result

# 解析 RCC PDF 文本
def parse_rcc_pdf(text: str) -> dict:
    result = empty_result()
    result["B"] = "RCC"
    match_date = re.search(r"Call-in Date\s*[:：]?\s*(\d{4}/\d{2}/\d{2})", text)
    if match_date:
        result["A"] = datetime.strptime(match_date.group(1), "%Y/%m/%d").strftime("%Y-%m-%d")
        date_obj = datetime.strptime(result["A"], "%Y-%m-%d")
        result["K"] = (date_obj + timedelta(days=10)).strftime("%Y-%m-%d")
        result["N"] = (date_obj + timedelta(days=12)).strftime("%Y-%m-%d")
        result["O1"] = result["O2"] = result["A"]
    result["C"] = re.search(r"Call Reference No\s*[:：]?\s*(\S+)", text).group(1) if "Call Reference No" in text else ""
    result["F"] = re.search(r"Contact Tel No\s*[:：]?\s*(\d+)", text).group(1) if "Contact Tel No" in text else ""
    result["G"] = re.search(r"斜坡編號#(\S+)", text).group(1) if "斜坡編號#" in text else ""
    result["H"] = re.search(r"Location of Building\s*[:：]?\s*(\S+)", text).group(1) if "Location of Building" in text else ""
    result["I"] = "遮光網鬆脫需維修" if "遮光網" in text else "斜坡維修"
    result["J"] = "斜坡"
    result["Q"] = text[:500]
    return result

# 统一调度函数
def parse_file(filename: str, text: str) -> dict:
    filename = filename.lower()
    if filename.endswith(".txt") and "1823 CASE" in text:
        return parse_1823_txt(text)
    elif filename.endswith(".txt") and "Reply Slip" in text:
        return parse_email_txt(text)
    elif filename.endswith(".pdf") and "TREE MANAGEMENT OFFICE" in text:
        return parse_tmo_pdf(text)
    elif filename.endswith(".pdf") and "Repair Request" in text:
        return parse_rcc_pdf(text)
    else:
        return empty_result()
