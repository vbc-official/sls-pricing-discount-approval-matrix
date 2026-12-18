#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
