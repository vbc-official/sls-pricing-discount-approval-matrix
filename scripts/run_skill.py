#!/usr/bin/env python3
"""Python runner and input validator for sls-pricing-discount-approval-matrix."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "186",
  "slug": "sls-pricing-discount-approval-matrix",
  "title": "Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng",
  "description": "Thiết lập Ma trận chiết khấu (Discount Matrix) và quy trình phân cấp thẩm quyền phê duyệt giá theo biên lợi nhuận gộp, quy mô đơn hàng và điều kiện thanh toán nhằm bảo vệ lợi nhuận doanh nghiệp và đẩy nhanh tốc độ chốt deal.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Cơ cấu giá vốn & Biên lợi nhuận mục tiêu",
      "detail": "Giá vốn hàng bán (COGS), chi phí triển khai trực tiếp, biên lợi nhuận gộp chuẩn và biên tối thiểu cho phép."
    },
    {
      "field": "Cơ cấu cấp bậc nhân sự",
      "detail": "Các cấp phê duyệt: Sales Executive, Sales Manager/Team Lead, Sales Director, CFO/CEO."
    },
    {
      "field": "Các yếu tố đổi lấy chiết khấu (Value Levers)",
      "detail": "Số lượng mua (Volume), thời hạn cam kết (12/24/36 tháng), tỷ lệ trả trước (Upfront Payment)."
    },
    {
      "field": "Lịch sử mức giảm giá thực tế",
      "detail": "Mức chiết khấu trung bình và biên độ giảm giá phổ biến trong các hợp đồng 6 tháng qua."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tính toán sàn biên lợi nhuận và mức chiết khấu tối đa",
      "actions": [
        "Xác định Biên lợi nhuận gộp tối thiểu (Margin Floor) mà doanh nghiệp bắt buộc phải giữ để không bị lỗ sau khi trừ chi phí bán hàng và vận hành.",
        "Quy đổi sàn lợi nhuận thành trần chiết khấu tối đa cho từng dòng sản phẩm/dịch vụ."
      ]
    },
    {
      "stepTitle": "Thiết lập Ma trận Chiết khấu theo Thẩm quyền (Approval Tiers)",
      "actions": [
        "Cấp 1 (Sales Executive): Tự chủ chiết khấu 0-5% nếu đáp ứng điều kiện chuẩn (thanh toán đúng hạn, không phát sinh tùy biến).",
        "Cấp 2 (Sales Manager): Duyệt mức 6-12% khi có cam kết số lượng hoặc hợp đồng năm; Cấp 3 (Director/CFO): Duyệt > 12% hoặc điều khoản thanh toán đặc biệt."
      ]
    },
    {
      "stepTitle": "Gắn điều kiện đối ứng (Give-Get) cho từng nấc chiết khấu",
      "actions": [
        "Quy định rõ muốn giảm thêm X% thì khách hàng phải đáp ứng điều kiện tương ứng (ví dụ: thanh toán 100% trước khi triển khai, ký hợp đồng 2 năm, hoặc cam kết sản lượng tối thiểu).",
        "Ưu tiên tặng thêm giá trị sản phẩm/dịch vụ biên lợi nhuận cao (gói hỗ trợ, tính năng phụ) thay vì giảm trực tiếp vào đơn giá."
      ]
    },
    {
      "stepTitle": "Thiết lập quy trình và SLA duyệt giá nhanh trên CRM",
      "actions": [
        "Tạo biểu mẫu xin duyệt giá chuẩn (Deal Desk Form) gồm: Giá niêm yết, Giá đề xuất, Lý do cạnh tranh, Điều kiện đối ứng, Biên lợi nhuận ước tính.",
        "Cam kết thời gian phê duyệt nội bộ (ví dụ: <= 2 giờ làm việc cho Cấp 2, <= 24 giờ cho Cấp 3) để không làm chậm tiến độ chốt hợp đồng."
      ]
    },
    {
      "stepTitle": "Kiểm toán chiết khấu và gắn vào cơ chế thưởng Sales",
      "actions": [
        "Theo dõi chỉ số Chiết khấu trung bình theo từng nhân viên Sales hàng tháng để phát hiện người lạm dụng giảm giá.",
        "Áp dụng cơ chế giảm tỷ lệ hoa hồng nếu Sales bán dưới ngưỡng giá chuẩn mà không có lý do chiến lược."
      ]
    }
  ],
  "rules": [
    "Công thức kiểm tra Biên lợi nhuận sau chiết khấu: Gross Margin (%) = (Giá thực bán sau chiết khấu - Giá vốn trực tiếp) / Giá thực bán x 100%.",
    "Tác động đòn bẩy của giảm giá: Với sản phẩm có biên lợi nhuận 30%, giảm giá 10% sẽ làm mất 33% lợi nhuận gộp nếu sản lượng không tăng tương ứng.",
    "Nguyên tắc xuất hóa đơn: Chiết khấu thương mại giảm trực tiếp trên hóa đơn GTGT phải thể hiện đúng giá thực thanh toán theo quy định thuế hiện hành."
  ],
  "pitfalls": [
    "Cho phép Sales lấy mức chiết khấu tối đa làm giá chào mặc định ngay từ đầu để dễ bán hàng.",
    "Không tính tác động của chiết khấu lên lợi nhuận ròng, dẫn đến doanh thu tăng cao nhưng công ty không có lãi.",
    "Quy trình duyệt giá rườm rà mất nhiều ngày khiến mất cơ hội chốt đơn vào cuối tháng/cuối quý."
  ],
  "checklist": [
    "Bảng Ma trận Chiết khấu và Thẩm quyền phê duyệt (Tier 1, 2, 3, Deal Desk).",
    "Bảng quy đổi điều kiện đối ứng (Give-Get) theo sản lượng, kỳ hạn và thanh toán.",
    "Mẫu phiếu đề nghị duyệt giá nhanh (Deal Approval Request) tích hợp trên CRM.",
    "Báo cáo theo dõi Tỷ lệ chiết khấu trung bình và Biên lợi nhuận gộp theo từng nhân viên."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
