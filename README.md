# Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-enterprise-risk-register` | **Giấy phép:** MIT

Thiết lập hệ thống quản trị rủi ro doanh nghiệp (Enterprise Risk Management) theo chuẩn COSO/ISO 31000: nhận diện rủi ro chiến lược - tài chính - pháp lý - vận hành, chấm điểm ma trận xác suất và tác động, xây dựng kịch bản ứng phó.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp mở rộng quy mô nhanh hoặc bước vào ngành nghề mới có nhiều rủi ro pháp lý, chuỗi cung ứng hoặc an toàn thông tin.
- Ban lãnh đạo muốn chủ động phòng ngừa khủng hoảng thanh khoản, mất khách hàng lớn hoặc đứt gãy vận hành thay vì chạy theo xử lý sự cố.
- Hội đồng quản trị hoặc nhà đầu tư chiến lược yêu cầu báo cáo quản trị rủi ro định kỳ hàng quý/năm.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-enterprise-risk-register` để thực hiện: Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Sổ đăng ký rủi ro doanh nghiệp (ERM) và phương án dự phòng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Tiêu chuẩn quốc tế ISO 31000:2018 về Quản lý rủi ro - Hướng dẫn áp dụng.
- Khung quản trị rủi ro doanh nghiệp COSO ERM (Enterprise Risk Management).
- Nghĩa vụ quản trị rủi ro của HĐQT và Ban điều hành theo Luật Doanh nghiệp 2020 và Thông lệ quản trị công ty tốt.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Kế hoạch kinh doanh & Quy trình lõi** | Các mục tiêu chiến lược năm, chuỗi cung ứng, hệ thống IT và các hợp đồng trọng yếu. |
| **Lịch sử sự cố 24 tháng qua** | Các sự cố đã từng xảy ra (truy thu thuế, mất điện/hệ thống, khiếu nại khách hàng, nghỉ việc hàng loạt...). |
| **Danh sách đối tác & Khách hàng tập trung** | Tỷ trọng doanh thu từ top 5 khách hàng và tỷ trọng phụ thuộc vào top 5 nhà cung cấp. |
| **Khẩu vị rủi ro (Risk Appetite) của HĐQT** | Mức độ tổn thất tài chính hoặc uy tín tối đa mà doanh nghiệp chấp nhận được. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Kế hoạch kinh doanh & Quy trình lõi": "<Các mục tiêu chiến lược năm, chuỗi cung ứng, hệ >",
  "Lịch sử sự cố 24 tháng qua": "<Các sự cố đã từng xảy ra (truy thu thuế, mất điệ>",
  "Danh sách đối tác & Khách hàng tập trung": "<Tỷ trọng doanh thu từ top 5 khách hàng và tỷ trọ>",
  "Khẩu vị rủi ro (Risk Appetite) của HĐQT": "<Mức độ tổn thất tài chính hoặc uy tín tối đa mà >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Nhận diện rủi ro theo 5 nhóm trụ cột
  - Tổ chức workshop giữa CEO và các Trưởng khối để liệt kê rủi ro theo 5 nhóm: Chiến lược & Thị trường, Tài chính & Thanh khoản, Vận hành & Chuỗi cung ứng, Pháp lý & Tuân thủ, Công nghệ & Nhân sự.
  - Mô tả rõ mỗi rủi ro theo cấu trúc: Nguyên nhân gốc - Sự kiện rủi ro - Hệ quả tác động.

### Bước 2: Đánh giá và chấm điểm Ma trận Rủi ro (Risk Heatmap)
  - Chấm điểm Xác suất xảy ra (Likelihood: 1-5) và Mức độ tác động (Impact: 1-5) cho từng rủi ro khi chưa có kiểm soát (Inherent Risk).
  - Tính điểm rủi ro = Likelihood x Impact (thang 1-25) và phân loại thành 4 mức: Thấp (1-4), Trung bình (5-9), Cao (10-15), Nghiêm trọng (16-25).

### Bước 3: Lựa chọn chiến lược xử lý rủi ro (4T)
  - Áp dụng 1 trong 4 phương án cho từng rủi ro từ mức Trung bình trở lên: Treat (Giảm thiểu), Transfer (Chuyển giao qua bảo hiểm/hợp đồng), Terminate (Chấm dứt hoạt động gây rủi ro), Tolerate (Chấp nhận có giám sát).
  - Chỉ định 01 Risk Owner cho mỗi rủi ro Cao và Nghiêm trọng.

### Bước 4: Thiết lập Chỉ báo cảnh báo sớm (KRI) và Kế hoạch dự phòng (BCP)
  - Đặt ra các Key Risk Indicators (KRI) có ngưỡng kích hoạt hành động (ví dụ: tỷ trọng 1 khách hàng > 30% doanh thu, tiền mặt < 2 tháng chi phí).
  - Soạn thảo kịch bản ứng phó khẩn cấp (Contingency Plan) cho Top 5 rủi ro Nghiêm trọng nhất.

### Bước 5: Rà soát và cập nhật Sổ đăng ký rủi ro hàng quý
  - Đánh giá lại điểm rủi ro còn lại (Residual Risk) sau khi đã áp dụng biện pháp kiểm soát.
  - Báo cáo Top 10 rủi ro trọng yếu lên Ban điều hành và HĐQT trong kỳ họp quý.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điểm Rủi ro (Risk Score) = Xác suất (1-5) x Mức độ tác động (1-5).
- Quy tắc kiểm soát bắt buộc: Mọi rủi ro có điểm >= 15 (Vùng Đỏ) bắt buộc phải có kế hoạch hành động giảm thiểu ngay trong quý và báo cáo hàng tháng.
- Rủi ro còn lại (Residual Risk) = Rủi ro cố hữu (Inherent Risk) - Hiệu quả của biện pháp kiểm soát hiện có.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Lập Sổ đăng ký rủi ro quá chung chung (ví dụ chỉ ghi 'Rủi ro thị trường' hoặc 'Rủi ro nhân sự') mà không chỉ rõ kịch bản cụ thể.
- [!] Đánh giá rủi ro xong để đó, không gắn KRI và không gán trách nhiệm theo dõi cho cá nhân cụ thể.
- [!] Bỏ qua rủi ro tập trung (concentration risk) khi quá phụ thuộc vào một khách hàng lớn, một nền tảng quảng cáo hoặc một nhân sự kỹ thuật duy nhất.

### Checklist đầu ra bắt buộc
- [ ] Sổ đăng ký rủi ro doanh nghiệp (Enterprise Risk Register) đầy đủ 5 nhóm trụ cột.
- [ ] Bản đồ nhiệt rủi ro (Risk Heatmap 5x5) thể hiện Top 10 rủi ro ưu tiên.
- [ ] Bảng Chỉ báo cảnh báo sớm (KRI) kèm ngưỡng kích hoạt hành động.
- [ ] Phương án dự phòng và duy trì hoạt động liên tục (BCP) cho Top 5 rủi ro nghiêm trọng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-enterprise-risk-register.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-enterprise-risk-register` (Windows) hoặc `~/.gemini/config/plugins/ceo-enterprise-risk-register` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-enterprise-risk-register/` vào `.agents/skills/ceo-enterprise-risk-register` hoặc `.claude/skills/ceo-enterprise-risk-register`.

### Cấu trúc tệp trong Repository
```text
ceo-enterprise-risk-register/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-enterprise-risk-register/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
