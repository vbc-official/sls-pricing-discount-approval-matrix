---
name: sls-pricing-discount-approval-matrix
description: >-
  Kích hoạt khi: Nhân viên Sales thường xuyên tự ý hứa giảm giá sâu để chốt đơn cho đạt doanh số, làm xói mòn nghiêm trọng biên lợi nhuận. Thiết lập Ma trận chiết khấu (Discount Matrix) và quy trình phân cấp thẩm quyền phê duyệt giá theo biên lợi nhuận gộp, quy mô đơn hàng và điều kiện thanh toán nhằm bảo vệ lợi nhuận doanh nghiệp và đẩy nhanh tốc độ chốt deal. Đầu ra: Bảng Ma trận Chiết khấu và Thẩm quyền phê duyệt (Tier 1, 2, 3, Deal Desk).
---

# Xây dựng Ma trận chiết khấu và thẩm quyền duyệt giá bán hàng

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Repository:** `vbc-official/sls-pricing-discount-approval-matrix`

## 1. Khi nào kích hoạt
- Nhân viên Sales thường xuyên tự ý hứa giảm giá sâu để chốt đơn cho đạt doanh số, làm xói mòn nghiêm trọng biên lợi nhuận.
- Quy trình xin sếp duyệt giá qua chat rời rạc, mất 2-3 ngày chờ đợi khiến khách hàng nguội lạnh hoặc chuyển sang đối thủ.
- Cần chuẩn hóa chính sách giá cho nhiều phân khúc khách hàng (bán lẻ, B2B, hợp đồng năm, mua số lượng lớn).

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Giá 16/2023/QH15 và Luật Thương mại 36/2005/QH11 (nguyên tắc niêm yết giá, khuyến mại, chiết khấu thương mại và xuất hóa đơn GTGT đúng giá thực bán).
- Nghị định 81/2018/NĐ-CP và các quy định sửa đổi về hoạt động xúc tiến thương mại (giới hạn mức giảm giá tối đa trong chương trình khuyến mại nếu áp dụng).
- Nguyên tắc quản trị Biên lợi nhuận gộp (Gross Margin Protection) và phân quyền phê duyệt (Approval Workflow).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cơ cấu giá vốn & Biên lợi nhuận mục tiêu** | Giá vốn hàng bán (COGS), chi phí triển khai trực tiếp, biên lợi nhuận gộp chuẩn và biên tối thiểu cho phép. |
| **Cơ cấu cấp bậc nhân sự** | Các cấp phê duyệt: Sales Executive, Sales Manager/Team Lead, Sales Director, CFO/CEO. |
| **Các yếu tố đổi lấy chiết khấu (Value Levers)** | Số lượng mua (Volume), thời hạn cam kết (12/24/36 tháng), tỷ lệ trả trước (Upfront Payment). |
| **Lịch sử mức giảm giá thực tế** | Mức chiết khấu trung bình và biên độ giảm giá phổ biến trong các hợp đồng 6 tháng qua. |

## 4. Quy trình thực hiện từng bước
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

## 5. Công thức & Quy tắc kiểm soát
- Công thức kiểm tra Biên lợi nhuận sau chiết khấu: Gross Margin (%) = (Giá thực bán sau chiết khấu - Giá vốn trực tiếp) / Giá thực bán x 100%.
- Tác động đòn bẩy của giảm giá: Với sản phẩm có biên lợi nhuận 30%, giảm giá 10% sẽ làm mất 33% lợi nhuận gộp nếu sản lượng không tăng tương ứng.
- Nguyên tắc xuất hóa đơn: Chiết khấu thương mại giảm trực tiếp trên hóa đơn GTGT phải thể hiện đúng giá thực thanh toán theo quy định thuế hiện hành.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Cho phép Sales lấy mức chiết khấu tối đa làm giá chào mặc định ngay từ đầu để dễ bán hàng.
- [!] Không tính tác động của chiết khấu lên lợi nhuận ròng, dẫn đến doanh thu tăng cao nhưng công ty không có lãi.
- [!] Quy trình duyệt giá rườm rà mất nhiều ngày khiến mất cơ hội chốt đơn vào cuối tháng/cuối quý.

### Checklist đầu ra bắt buộc
- [ ] Bảng Ma trận Chiết khấu và Thẩm quyền phê duyệt (Tier 1, 2, 3, Deal Desk).
- [ ] Bảng quy đổi điều kiện đối ứng (Give-Get) theo sản lượng, kỳ hạn và thanh toán.
- [ ] Mẫu phiếu đề nghị duyệt giá nhanh (Deal Approval Request) tích hợp trên CRM.
- [ ] Báo cáo theo dõi Tỷ lệ chiết khấu trung bình và Biên lợi nhuận gộp theo từng nhân viên.
