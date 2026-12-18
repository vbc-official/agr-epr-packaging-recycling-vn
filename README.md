# Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-epr-packaging-recycling-vn` | **Giấy phép:** MIT

Hướng dẫn doanh nghiệp sản xuất, nhập khẩu thực phẩm, đồ uống, nông sản đóng gói xác định đối tượng áp dụng EPR bao bì từ 01/01/2024 theo Luật BVMT 2020, tính toán khối lượng tái chế bắt buộc, lựa chọn tự tái chế hay đóng Quỹ Bảo vệ môi trường và kê khai trên Cổng thông tin EPR Quốc gia.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp sản xuất hoặc nhập khẩu hàng hóa đóng gói (thực phẩm, đồ uống, mỹ phẩm, phân bón, thuốc BVTV, thức ăn chăn nuôi...) cần kiểm tra xem mình có thuộc diện bắt buộc thực hiện EPR bao bì hay không.
- Cần tính toán chính xác định mức tái chế bắt buộc (Fs) cho từng loại bao bì (giấy/carton, nhựa cứng/mềm, kim loại, thủy tinh) và chi phí đóng góp tài chính vào Quỹ BVMT.
- Chuẩn bị hồ sơ đăng ký kế hoạch tái chế hoặc kê khai đóng góp tài chính trên Cổng thông tin điện tử EPR Quốc gia trước hạn 31/03 hàng năm.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-epr-packaging-recycling-vn` để thực hiện: Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thực hiện Trách nhiệm mở rộng của nhà sản xuất (EPR) bao bì tại VN."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ môi trường 2020 (Điều 54 về Trách nhiệm tái chế và Điều 55 về Trách nhiệm thu gom, xử lý chất thải của nhà sản xuất, nhập khẩu).
- Nghị định 08/2022/NĐ-CP (được sửa đổi, bổ sung bởi Nghị định 05/2025/NĐ-CP) quy định chi tiết tỷ lệ tái chế bắt buộc, quy cách tái chế và định mức chi phí tái chế hợp lý, hợp lệ (Fs).
- Thông tư 02/2022/TT-BTNMT và các Quyết định công bố định mức Fs, hệ số điều chỉnh của Bộ Tài nguyên và Môi trường.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Doanh thu & giá trị nhập khẩu** | Tổng doanh thu bán hàng và cung cấp dịch vụ năm trước (đối với nhà sản xuất) hoặc tổng giá trị nhập khẩu theo tờ khai hải quan (đối với nhà nhập khẩu) để xét ngưỡng miễn trừ. |
| **Ngành hàng & loại bao bì** | Sản phẩm đóng gói thuộc nhóm nào (thực phẩm, đồ uống, hóa mỹ phẩm, nông nghiệp...) và chất liệu bao bì thương phẩm (PET, HDPE, nhựa mềm, giấy carton, lon nhôm, thủy tinh). |
| **Khối lượng bao bì đưa ra thị trường** | Tổng khối lượng (kg hoặc tấn) bao bì thương phẩm bán ra thị trường hoặc nhập khẩu trong năm báo cáo (tách riêng bao bì cấp 1 và bao bì ngoài nếu thuộc phạm vi). |
| **Phương án thực hiện dự kiến** | Tự tổ chức tái chế (thuê đơn vị tái chế đạt chuẩn/PRO) hay đóng góp tài chính vào Quỹ Bảo vệ môi trường Việt Nam. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Doanh thu & giá trị nhập khẩu": "<Tổng doanh thu bán hàng và cung cấp dịch vụ năm >",
  "Ngành hàng & loại bao bì": "<Sản phẩm đóng gói thuộc nhóm nào (thực phẩm, đồ >",
  "Khối lượng bao bì đưa ra thị trường": "<Tổng khối lượng (kg hoặc tấn) bao bì thương phẩm>",
  "Phương án thực hiện dự kiến": "<Tự tổ chức tái chế (thuê đơn vị tái chế đạt chuẩ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra đối tượng áp dụng và các trường hợp được miễn trừ EPR
  - Xác định sản phẩm của doanh nghiệp có thuộc nhóm bao bì thương phẩm của 06 ngành hàng bắt buộc (Thực phẩm, Mỹ phẩm, Thuốc, Phân bón & thức ăn chăn nuôi, Chất tẩy rửa, Xi măng) theo Phụ lục XXII NĐ 08/2022 hay không.
  - Kiểm tra điều kiện miễn trừ: Nhà sản xuất có doanh thu bán hàng năm trước dưới 30 tỷ đồng, hoặc Nhà nhập khẩu có tổng giá trị nhập khẩu năm trước dưới 20 tỷ đồng, hoặc bao bì sản xuất để xuất khẩu, tạm nhập tái xuất.

### Bước 2: Thống kê khối lượng bao bì theo từng chất liệu và tra cứu tỷ lệ tái chế
  - Cân đo định mức khối lượng bao bì rỗng trên mỗi đơn vị sản phẩm nhân với tổng sản lượng bán ra/nhập khẩu để ra tổng khối lượng từng loại chất liệu (nhựa PET, nhựa mềm đơn/đa lớp, giấy/carton, kim loại, thủy tinh).
  - Tra cứu tỷ lệ tái chế bắt buộc (%) tương ứng với từng loại bao bì (ví dụ bao bì giấy/carton 20%, nhựa PET cứng 22%, lon nhôm 22%, thủy tinh 15%... theo lộ trình nghị định).

### Bước 3: So sánh chi phí giữa Phương án Tự tái chế và Đóng góp tài chính (Quỹ)
  - Tính số tiền phải đóng vào Quỹ Bảo vệ môi trường theo công thức `F = R x V x Fs` (với Fs là định mức chi phí tái chế hợp lý hợp lệ do nhà nước ban hành).
  - Khảo sát báo giá từ các đơn vị tái chế hợp pháp hoặc Tổ chức đại diện nhà sản xuất (PRO) để so sánh chi phí và rủi ro hồ sơ chứng từ nếu chọn tự tái chế.

### Bước 4: Đăng ký kế hoạch và kê khai trên Cổng thông tin EPR Quốc gia
  - Tạo tài khoản và nộp Kế hoạch tái chế (nếu tự tái chế) hoặc Bản kê khai đóng góp tài chính (nếu đóng Quỹ) trên Cổng thông tin điện tử EPR Quốc gia trước ngày 31/03 hàng năm.
  - Thực hiện chuyển khoản nộp tiền vào Quỹ BVMT theo đúng thời hạn quy định (hoặc theo kỳ) nếu chọn phương án đóng góp tài chính.

### Bước 5: Lưu trữ hồ sơ quyết toán và kiểm toán khối lượng tái chế
  - Nếu tự tái chế, thu thập đầy đủ hợp đồng tái chế, biên bản giao nhận phế liệu, hóa đơn tài chính và chứng từ chứng minh đầu ra sản phẩm tái chế đạt quy cách.
  - Nộp Báo cáo kết quả thực hiện tái chế năm trước trước ngày 31/03 năm sau và lưu trữ hồ sơ tối thiểu 5 năm phục vụ thanh tra.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức tính khối lượng tái chế bắt buộc: `Khối lượng bắt buộc (kg) = Tổng khối lượng bao bì đưa ra thị trường (kg) x Tỷ lệ tái chế bắt buộc (R)`.
- Công thức tính tiền đóng góp vào Quỹ BVMT: `F = R x V x Fs` (trong đó R là tỷ lệ tái chế bắt buộc, V là khối lượng bao bì đưa ra thị trường tính bằng kg, Fs là định mức chi phí tái chế tính bằng VNĐ/kg).
- Ngưỡng miễn trừ EPR bao bì (Điều 77 NĐ 08/2022/NĐ-CP): Doanh thu dưới 30 tỷ đồng/năm (với nhà sản xuất) hoặc Tổng giá trị nhập khẩu dưới 20 tỷ đồng/năm (với nhà nhập khẩu).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Tưởng rằng doanh nghiệp nông sản nhỏ hoặc hàng đóng gói bán nội địa không liên quan đến EPR, dẫn đến quên kê khai dù doanh thu vượt 30 tỷ đồng.
- [!] Tính nhầm cả khối lượng hàng hóa bên trong thay vì chỉ tính khối lượng vỏ bao bì rỗng.
- [!] Thuê đơn vị thu mua phế liệu nhỏ lẻ không có Giấy phép môi trường tái chế hợp lệ nên không được công nhận kết quả tái chế khi quyết toán.

### Checklist đầu ra bắt buộc
- [ ] Bảng kiểm tra ngưỡng miễn trừ và phân loại danh mục bao bì chịu EPR
- [ ] Bảng tính Excel khối lượng tái chế bắt buộc và dự toán tiền đóng Quỹ BVMT (`F = R x V x Fs`)
- [ ] Bảng so sánh chi phí và rủi ro giữa Tự tái chế (qua PRO/Nhà tái chế) và Đóng góp tài chính
- [ ] Checklist thủ tục kê khai và nộp hồ sơ trên Cổng thông tin EPR Quốc gia trước 31/03

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-epr-packaging-recycling-vn.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-epr-packaging-recycling-vn` (Windows) hoặc `~/.gemini/config/plugins/agr-epr-packaging-recycling-vn` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-epr-packaging-recycling-vn/` vào `.agents/skills/agr-epr-packaging-recycling-vn` hoặc `.claude/skills/agr-epr-packaging-recycling-vn`.

### Cấu trúc tệp trong Repository
```text
agr-epr-packaging-recycling-vn/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-epr-packaging-recycling-vn/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
