#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
