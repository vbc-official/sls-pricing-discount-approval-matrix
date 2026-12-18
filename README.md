# Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-pricing-discount-approval-matrix` | **Giấy phép:** MIT

Thiết lập Ma trận chiết khấu (Discount Matrix) và quy trình phân cấp thẩm quyền phê duyệt giá theo biên lợi nhuận gộp, quy mô đơn hàng và điều kiện thanh toán nhằm bảo vệ lợi nhuận doanh nghiệp và đẩy nhanh tốc độ chốt deal.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nhân viên Sales thường xuyên tự ý hứa giảm giá sâu để chốt đơn cho đạt doanh số, làm xói mòn nghiêm trọng biên lợi nhuận.
- Quy trình xin sếp duyệt giá qua chat rời rạc, mất 2-3 ngày chờ đợi khiến khách hàng nguội lạnh hoặc chuyển sang đối thủ.
- Cần chuẩn hóa chính sách giá cho nhiều phân khúc khách hàng (bán lẻ, B2B, hợp đồng năm, mua số lượng lớn).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-pricing-discount-approval-matrix` để thực hiện: Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Giá 16/2023/QH15 và Luật Thương mại 36/2005/QH11 (nguyên tắc niêm yết giá, khuyến mại, chiết khấu thương mại và xuất hóa đơn GTGT đúng giá thực bán).
- Nghị định 81/2018/NĐ-CP và các quy định sửa đổi về hoạt động xúc tiến thương mại (giới hạn mức giảm giá tối đa trong chương trình khuyến mại nếu áp dụng).
- Nguyên tắc quản trị Biên lợi nhuận gộp (Gross Margin Protection) và phân quyền phê duyệt (Approval Workflow).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cơ cấu giá vốn & Biên lợi nhuận mục tiêu** | Giá vốn hàng bán (COGS), chi phí triển khai trực tiếp, biên lợi nhuận gộp chuẩn và biên tối thiểu cho phép. |
| **Cơ cấu cấp bậc nhân sự** | Các cấp phê duyệt: Sales Executive, Sales Manager/Team Lead, Sales Director, CFO/CEO. |
| **Các yếu tố đổi lấy chiết khấu (Value Levers)** | Số lượng mua (Volume), thời hạn cam kết (12/24/36 tháng), tỷ lệ trả trước (Upfront Payment). |
| **Lịch sử mức giảm giá thực tế** | Mức chiết khấu trung bình và biên độ giảm giá phổ biến trong các hợp đồng 6 tháng qua. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Cơ cấu giá vốn & Biên lợi nhuận mục tiêu": "<Giá vốn hàng bán (COGS), chi phí triển khai trực>",
  "Cơ cấu cấp bậc nhân sự": "<Các cấp phê duyệt: Sales Executive, Sales Manage>",
  "Các yếu tố đổi lấy chiết khấu (Value Levers)": "<Số lượng mua (Volume), thời hạn cam kết (12/24/3>",
  "Lịch sử mức giảm giá thực tế": "<Mức chiết khấu trung bình và biên độ giảm giá ph>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tính toán sàn biên lợi nhuận và mức chiết khấu tối đa
  - Xác định Biên lợi nhuận gộp tối thiểu (Margin Floor) mà doanh nghiệp bắt buộc phải giữ để không bị lỗ sau khi trừ chi phí bán hàng và vận hành.
  - Quy đổi sàn lợi nhuận thành trần chiết khấu tối đa cho từng dòng sản phẩm/dịch vụ.

### Bước 2: Thiết lập Ma trận Chiết khấu theo Thẩm quyền (Approval Tiers)
  - Cấp 1 (Sales Executive): Tự chủ chiết khấu 0-5% nếu đáp ứng điều kiện chuẩn (thanh toán đúng hạn, không phát sinh tùy biến).
  - Cấp 2 (Sales Manager): Duyệt mức 6-12% khi có cam kết số lượng hoặc hợp đồng năm; Cấp 3 (Director/CFO): Duyệt > 12% hoặc điều khoản thanh toán đặc biệt.

### Bước 3: Gắn điều kiện đối ứng (Give-Get) cho từng nấc chiết khấu
  - Quy định rõ muốn giảm thêm X% thì khách hàng phải đáp ứng điều kiện tương ứng (ví dụ: thanh toán 100% trước khi triển khai, ký hợp đồng 2 năm, hoặc cam kết sản lượng tối thiểu).
  - Ưu tiên tặng thêm giá trị sản phẩm/dịch vụ biên lợi nhuận cao (gói hỗ trợ, tính năng phụ) thay vì giảm trực tiếp vào đơn giá.

### Bước 4: Thiết lập quy trình và SLA duyệt giá nhanh trên CRM
  - Tạo biểu mẫu xin duyệt giá chuẩn (Deal Desk Form) gồm: Giá niêm yết, Giá đề xuất, Lý do cạnh tranh, Điều kiện đối ứng, Biên lợi nhuận ước tính.
  - Cam kết thời gian phê duyệt nội bộ (ví dụ: <= 2 giờ làm việc cho Cấp 2, <= 24 giờ cho Cấp 3) để không làm chậm tiến độ chốt hợp đồng.

### Bước 5: Kiểm toán chiết khấu và gắn vào cơ chế thưởng Sales
  - Theo dõi chỉ số Chiết khấu trung bình theo từng nhân viên Sales hàng tháng để phát hiện người lạm dụng giảm giá.
  - Áp dụng cơ chế giảm tỷ lệ hoa hồng nếu Sales bán dưới ngưỡng giá chuẩn mà không có lý do chiến lược.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức kiểm tra Biên lợi nhuận sau chiết khấu: Gross Margin (%) = (Giá thực bán sau chiết khấu - Giá vốn trực tiếp) / Giá thực bán x 100%.
- Tác động đòn bẩy của giảm giá: Với sản phẩm có biên lợi nhuận 30%, giảm giá 10% sẽ làm mất 33% lợi nhuận gộp nếu sản lượng không tăng tương ứng.
- Nguyên tắc xuất hóa đơn: Chiết khấu thương mại giảm trực tiếp trên hóa đơn GTGT phải thể hiện đúng giá thực thanh toán theo quy định thuế hiện hành.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cho phép Sales lấy mức chiết khấu tối đa làm giá chào mặc định ngay từ đầu để dễ bán hàng.
- [!] Không tính tác động của chiết khấu lên lợi nhuận ròng, dẫn đến doanh thu tăng cao nhưng công ty không có lãi.
- [!] Quy trình duyệt giá rườm rà mất nhiều ngày khiến mất cơ hội chốt đơn vào cuối tháng/cuối quý.

### Checklist đầu ra bắt buộc
- [ ] Bảng Ma trận Chiết khấu và Thẩm quyền phê duyệt (Tier 1, 2, 3, Deal Desk).
- [ ] Bảng quy đổi điều kiện đối ứng (Give-Get) theo sản lượng, kỳ hạn và thanh toán.
- [ ] Mẫu phiếu đề nghị duyệt giá nhanh (Deal Approval Request) tích hợp trên CRM.
- [ ] Báo cáo theo dõi Tỷ lệ chiết khấu trung bình và Biên lợi nhuận gộp theo từng nhân viên.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-pricing-discount-approval-matrix.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-pricing-discount-approval-matrix` (Windows) hoặc `~/.gemini/config/plugins/sls-pricing-discount-approval-matrix` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-pricing-discount-approval-matrix/` vào `.agents/skills/sls-pricing-discount-approval-matrix` hoặc `.claude/skills/sls-pricing-discount-approval-matrix`.

### Cấu trúc tệp trong Repository
```text
sls-pricing-discount-approval-matrix/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-pricing-discount-approval-matrix/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
