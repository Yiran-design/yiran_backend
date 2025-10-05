from pydantic import BaseModel, Field

class SRRFields(BaseModel):
    A: str = Field(default="", title="接收日期")
    B: str = Field(default="", title="來源渠道")
    C: str = Field(default="", title="案件編號")
    D: str = Field(default="", title="案件類型")
    E: str = Field(default="", title="市民姓名")
    F: str = Field(default="", title="聯絡方式")
    G: str = Field(default="", title="斜坡編號")
    H: str = Field(default="", title="地點")
    I: str = Field(default="", title="問題描述")
    J: str = Field(default="", title="主題分類")
    K: str = Field(default="", title="部門回覆期限")
    L: str = Field(default="", title="中期回覆日期")
    M: str = Field(default="", title="最終回覆日期")
    N: str = Field(default="", title="預計處理完成日期")
    O1: str = Field(default="", title="傳真日期")
    O2: str = Field(default="", title="電郵日期")
    P: str = Field(default="", title="附件數量")
    Q: str = Field(default="", title="案件摘要")

    model_config = {
        "json_schema_extra": {
            "example": {
                "A": "2025-01-19",
                "B": "1823",
                "C": "3-8583662447",
                "D": "General",
                "E": "NA",
                "F": "NA",
                "G": "15NE-A/F91",
                "H": "赤柱連合道 停車場",
                "I": "樹枝突出導致車輛損毀",
                "J": "樹木",
                "K": "2025-01-29",
                "L": "2025-01-28",
                "M": "2025-02-11",
                "N": "2025-01-31",
                "O1": "2025-01-19",
                "O2": "2025-01-19",
                "P": "2",
                "Q": "泊車範圍內有樹枝突出...多年都沒有及早被移除。"
            }
        }
    }
