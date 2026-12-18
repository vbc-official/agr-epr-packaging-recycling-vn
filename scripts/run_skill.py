#!/usr/bin/env python3
"""Python runner and input validator for agr-epr-packaging-recycling-vn."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "393",
  "slug": "agr-epr-packaging-recycling-vn",
  "title": "Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN",
  "description": "Hướng dẫn doanh nghiệp sản xuất, nhập khẩu thực phẩm, đồ uống, nông sản đóng gói xác định đối tượng áp dụng EPR bao bì từ 01/01/2024 theo Luật BVMT 2020, tính toán khối lượng tái chế bắt buộc, lựa chọn tự tái chế hay đóng Quỹ Bảo vệ môi trường và kê khai trên Cổng thông tin EPR Quốc gia.",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Doanh thu & giá trị nhập khẩu",
      "detail": "Tổng doanh thu bán hàng và cung cấp dịch vụ năm trước (đối với nhà sản xuất) hoặc tổng giá trị nhập khẩu theo tờ khai hải quan (đối với nhà nhập khẩu) để xét ngưỡng miễn trừ."
    },
    {
      "field": "Ngành hàng & loại bao bì",
      "detail": "Sản phẩm đóng gói thuộc nhóm nào (thực phẩm, đồ uống, hóa mỹ phẩm, nông nghiệp...) và chất liệu bao bì thương phẩm (PET, HDPE, nhựa mềm, giấy carton, lon nhôm, thủy tinh)."
    },
    {
      "field": "Khối lượng bao bì đưa ra thị trường",
      "detail": "Tổng khối lượng (kg hoặc tấn) bao bì thương phẩm bán ra thị trường hoặc nhập khẩu trong năm báo cáo (tách riêng bao bì cấp 1 và bao bì ngoài nếu thuộc phạm vi)."
    },
    {
      "field": "Phương án thực hiện dự kiến",
      "detail": "Tự tổ chức tái chế (thuê đơn vị tái chế đạt chuẩn/PRO) hay đóng góp tài chính vào Quỹ Bảo vệ môi trường Việt Nam."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra đối tượng áp dụng và các trường hợp được miễn trừ EPR",
      "actions": [
        "Xác định sản phẩm của doanh nghiệp có thuộc nhóm bao bì thương phẩm của 06 ngành hàng bắt buộc (Thực phẩm, Mỹ phẩm, Thuốc, Phân bón & thức ăn chăn nuôi, Chất tẩy rửa, Xi măng) theo Phụ lục XXII NĐ 08/2022 hay không.",
        "Kiểm tra điều kiện miễn trừ: Nhà sản xuất có doanh thu bán hàng năm trước dưới 30 tỷ đồng, hoặc Nhà nhập khẩu có tổng giá trị nhập khẩu năm trước dưới 20 tỷ đồng, hoặc bao bì sản xuất để xuất khẩu, tạm nhập tái xuất."
      ]
    },
    {
      "stepTitle": "Thống kê khối lượng bao bì theo từng chất liệu và tra cứu tỷ lệ tái chế",
      "actions": [
        "Cân đo định mức khối lượng bao bì rỗng trên mỗi đơn vị sản phẩm nhân với tổng sản lượng bán ra/nhập khẩu để ra tổng khối lượng từng loại chất liệu (nhựa PET, nhựa mềm đơn/đa lớp, giấy/carton, kim loại, thủy tinh).",
        "Tra cứu tỷ lệ tái chế bắt buộc (%) tương ứng với từng loại bao bì (ví dụ bao bì giấy/carton 20%, nhựa PET cứng 22%, lon nhôm 22%, thủy tinh 15%... theo lộ trình nghị định)."
      ]
    },
    {
      "stepTitle": "So sánh chi phí giữa Phương án Tự tái chế và Đóng góp tài chính (Quỹ)",
      "actions": [
        "Tính số tiền phải đóng vào Quỹ Bảo vệ môi trường theo công thức `F = R x V x Fs` (với Fs là định mức chi phí tái chế hợp lý hợp lệ do nhà nước ban hành).",
        "Khảo sát báo giá từ các đơn vị tái chế hợp pháp hoặc Tổ chức đại diện nhà sản xuất (PRO) để so sánh chi phí và rủi ro hồ sơ chứng từ nếu chọn tự tái chế."
      ]
    },
    {
      "stepTitle": "Đăng ký kế hoạch và kê khai trên Cổng thông tin EPR Quốc gia",
      "actions": [
        "Tạo tài khoản và nộp Kế hoạch tái chế (nếu tự tái chế) hoặc Bản kê khai đóng góp tài chính (nếu đóng Quỹ) trên Cổng thông tin điện tử EPR Quốc gia trước ngày 31/03 hàng năm.",
        "Thực hiện chuyển khoản nộp tiền vào Quỹ BVMT theo đúng thời hạn quy định (hoặc theo kỳ) nếu chọn phương án đóng góp tài chính."
      ]
    },
    {
      "stepTitle": "Lưu trữ hồ sơ quyết toán và kiểm toán khối lượng tái chế",
      "actions": [
        "Nếu tự tái chế, thu thập đầy đủ hợp đồng tái chế, biên bản giao nhận phế liệu, hóa đơn tài chính và chứng từ chứng minh đầu ra sản phẩm tái chế đạt quy cách.",
        "Nộp Báo cáo kết quả thực hiện tái chế năm trước trước ngày 31/03 năm sau và lưu trữ hồ sơ tối thiểu 5 năm phục vụ thanh tra."
      ]
    }
  ],
  "rules": [
    "Công thức tính khối lượng tái chế bắt buộc: `Khối lượng bắt buộc (kg) = Tổng khối lượng bao bì đưa ra thị trường (kg) x Tỷ lệ tái chế bắt buộc (R)`.",
    "Công thức tính tiền đóng góp vào Quỹ BVMT: `F = R x V x Fs` (trong đó R là tỷ lệ tái chế bắt buộc, V là khối lượng bao bì đưa ra thị trường tính bằng kg, Fs là định mức chi phí tái chế tính bằng VNĐ/kg).",
    "Ngưỡng miễn trừ EPR bao bì (Điều 77 NĐ 08/2022/NĐ-CP): Doanh thu dưới 30 tỷ đồng/năm (với nhà sản xuất) hoặc Tổng giá trị nhập khẩu dưới 20 tỷ đồng/năm (với nhà nhập khẩu)."
  ],
  "pitfalls": [
    "Tưởng rằng doanh nghiệp nông sản nhỏ hoặc hàng đóng gói bán nội địa không liên quan đến EPR, dẫn đến quên kê khai dù doanh thu vượt 30 tỷ đồng.",
    "Tính nhầm cả khối lượng hàng hóa bên trong thay vì chỉ tính khối lượng vỏ bao bì rỗng.",
    "Thuê đơn vị thu mua phế liệu nhỏ lẻ không có Giấy phép môi trường tái chế hợp lệ nên không được công nhận kết quả tái chế khi quyết toán."
  ],
  "checklist": [
    "Bảng kiểm tra ngưỡng miễn trừ và phân loại danh mục bao bì chịu EPR",
    "Bảng tính Excel khối lượng tái chế bắt buộc và dự toán tiền đóng Quỹ BVMT (`F = R x V x Fs`)",
    "Bảng so sánh chi phí và rủi ro giữa Tự tái chế (qua PRO/Nhà tái chế) và Đóng góp tài chính",
    "Checklist thủ tục kê khai và nộp hồ sơ trên Cổng thông tin EPR Quốc gia trước 31/03"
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
