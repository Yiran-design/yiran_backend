import re

def parse_srr_fields(text: str) -> dict:
    result = {}
    result["A"] = re.search(r"Date of Referral\s*[:\-]?\s*(\d{1,2} \w+ \d{4})", text)
    result["G"] = re.search(r"SA\d{4}_TS\d{3}", text)
    result["Q"] = re.search(r"COMMENTS FROM TMO.*?Target Assessment.*?", text, re.DOTALL)
    return {k: v.group(1) if v else "" for k, v in result.items()}
