#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
