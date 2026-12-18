#!/usr/bin/env python3
"""Python runner and input validator for ceo-enterprise-risk-register."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "483",
  "slug": "ceo-enterprise-risk-register",
  "title": "Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng",
  "description": "Thiết lập hệ thống quản trị rủi ro doanh nghiệp (Enterprise Risk Management) theo chuẩn COSO/ISO 31000: nhận diện rủi ro chiến lược - tài chính - pháp lý - vận hành, chấm điểm ma trận xác suất và tác động, xây dựng kịch bản ứng phó.",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Kế hoạch kinh doanh & Quy trình lõi",
      "detail": "Các mục tiêu chiến lược năm, chuỗi cung ứng, hệ thống IT và các hợp đồng trọng yếu."
    },
    {
      "field": "Lịch sử sự cố 24 tháng qua",
      "detail": "Các sự cố đã từng xảy ra (truy thu thuế, mất điện/hệ thống, khiếu nại khách hàng, nghỉ việc hàng loạt...)."
    },
    {
      "field": "Danh sách đối tác & Khách hàng tập trung",
      "detail": "Tỷ trọng doanh thu từ top 5 khách hàng và tỷ trọng phụ thuộc vào top 5 nhà cung cấp."
    },
    {
      "field": "Khẩu vị rủi ro (Risk Appetite) của HĐQT",
      "detail": "Mức độ tổn thất tài chính hoặc uy tín tối đa mà doanh nghiệp chấp nhận được."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Nhận diện rủi ro theo 5 nhóm trụ cột",
      "actions": [
        "Tổ chức workshop giữa CEO và các Trưởng khối để liệt kê rủi ro theo 5 nhóm: Chiến lược & Thị trường, Tài chính & Thanh khoản, Vận hành & Chuỗi cung ứng, Pháp lý & Tuân thủ, Công nghệ & Nhân sự.",
        "Mô tả rõ mỗi rủi ro theo cấu trúc: Nguyên nhân gốc - Sự kiện rủi ro - Hệ quả tác động."
      ]
    },
    {
      "stepTitle": "Đánh giá và chấm điểm Ma trận Rủi ro (Risk Heatmap)",
      "actions": [
        "Chấm điểm Xác suất xảy ra (Likelihood: 1-5) và Mức độ tác động (Impact: 1-5) cho từng rủi ro khi chưa có kiểm soát (Inherent Risk).",
        "Tính điểm rủi ro = Likelihood x Impact (thang 1-25) và phân loại thành 4 mức: Thấp (1-4), Trung bình (5-9), Cao (10-15), Nghiêm trọng (16-25)."
      ]
    },
    {
      "stepTitle": "Lựa chọn chiến lược xử lý rủi ro (4T)",
      "actions": [
        "Áp dụng 1 trong 4 phương án cho từng rủi ro từ mức Trung bình trở lên: Treat (Giảm thiểu), Transfer (Chuyển giao qua bảo hiểm/hợp đồng), Terminate (Chấm dứt hoạt động gây rủi ro), Tolerate (Chấp nhận có giám sát).",
        "Chỉ định 01 Risk Owner cho mỗi rủi ro Cao và Nghiêm trọng."
      ]
    },
    {
      "stepTitle": "Thiết lập Chỉ báo cảnh báo sớm (KRI) và Kế hoạch dự phòng (BCP)",
      "actions": [
        "Đặt ra các Key Risk Indicators (KRI) có ngưỡng kích hoạt hành động (ví dụ: tỷ trọng 1 khách hàng > 30% doanh thu, tiền mặt < 2 tháng chi phí).",
        "Soạn thảo kịch bản ứng phó khẩn cấp (Contingency Plan) cho Top 5 rủi ro Nghiêm trọng nhất."
      ]
    },
    {
      "stepTitle": "Rà soát và cập nhật Sổ đăng ký rủi ro hàng quý",
      "actions": [
        "Đánh giá lại điểm rủi ro còn lại (Residual Risk) sau khi đã áp dụng biện pháp kiểm soát.",
        "Báo cáo Top 10 rủi ro trọng yếu lên Ban điều hành và HĐQT trong kỳ họp quý."
      ]
    }
  ],
  "rules": [
    "Điểm Rủi ro (Risk Score) = Xác suất (1-5) x Mức độ tác động (1-5).",
    "Quy tắc kiểm soát bắt buộc: Mọi rủi ro có điểm >= 15 (Vùng Đỏ) bắt buộc phải có kế hoạch hành động giảm thiểu ngay trong quý và báo cáo hàng tháng.",
    "Rủi ro còn lại (Residual Risk) = Rủi ro cố hữu (Inherent Risk) - Hiệu quả của biện pháp kiểm soát hiện có."
  ],
  "pitfalls": [
    "Lập Sổ đăng ký rủi ro quá chung chung (ví dụ chỉ ghi 'Rủi ro thị trường' hoặc 'Rủi ro nhân sự') mà không chỉ rõ kịch bản cụ thể.",
    "Đánh giá rủi ro xong để đó, không gắn KRI và không gán trách nhiệm theo dõi cho cá nhân cụ thể.",
    "Bỏ qua rủi ro tập trung (concentration risk) khi quá phụ thuộc vào một khách hàng lớn, một nền tảng quảng cáo hoặc một nhân sự kỹ thuật duy nhất."
  ],
  "checklist": [
    "Sổ đăng ký rủi ro doanh nghiệp (Enterprise Risk Register) đầy đủ 5 nhóm trụ cột.",
    "Bản đồ nhiệt rủi ro (Risk Heatmap 5x5) thể hiện Top 10 rủi ro ưu tiên.",
    "Bảng Chỉ báo cảnh báo sớm (KRI) kèm ngưỡng kích hoạt hành động.",
    "Phương án dự phòng và duy trì hoạt động liên tục (BCP) cho Top 5 rủi ro nghiêm trọng."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
