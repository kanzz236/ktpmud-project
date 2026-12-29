# Tiêu chí chấp nhận và độ ưu tiên — ThamThuoc v1.1

Bổ sung hồi cứu 29/12/2026 để làm rõ [20 User Story](user_stories.md) và [RTM đầy đủ](../RTM.md). Must = cốt lõi MVP/độ an toàn; Should = chức năng bổ sung. Đây là tiêu chí nghiệm thu, không phải tất cả đã test đạt. Trạng thái dưới đây phản ánh kết quả đã có ngày 16/12, cần kiểm chứng lại tại SHA cuối. Tên thuốc/hồ sơ dùng trong test là dữ liệu giả.

| Mã | Ưu tiên | Tiêu chí chấp nhận kiểm chứng được | Thiết kế/API | Test & trạng thái |
|---|---|---|---|---|
| US01 | Must | Tìm tên có/không dấu hoặc hoa/thường trả danh sách phù hợp; từ khóa không tồn tại trả danh sách rỗng. | GET /medicines | BE04–06, FE02–03; đạt phạm vi đã test |
| US02 | Must | Mở ID có thật hiển thị tên, hoạt chất và dữ liệu có sẵn; ID không tồn tại trả 404. | GET /medicines/{id} | BE07–08, FE04; đạt phạm vi đã test |
| US03 | Must | Ảnh hợp lệ tạo kết quả nhận diện bao bì; ảnh lỗi có phản hồi, không tự xác nhận ứng viên. | POST /api/v1/medicines/identify-by-image | BE31–37; một phần, test provider mô phỏng |
| US04 | Should | Chỉ liệt kê sản phẩm cùng tập hoạt chất đã xác minh, không tuyên bố có thể tự thay thuốc. | GET /medicines/{id}/detail-with-alternatives | BE08, FE04; đạt phần API |
| US05 | Must | Ảnh đơn hợp lệ trả danh sách thuốc; trường thiếu/không rõ được đánh dấu; ảnh sai báo lỗi. | POST /api/v1/ocr/scan | BE30, BE33–37, RX01–04; một phần, còn sai/thiếu dòng |
| US06 | Must | Nhập ít nhất một thuốc; lưu đơn và trả phân tích, danh sách rỗng/ID không hợp lệ bị từ chối. | POST /api/v1/prescriptions/manual | BE22–23, FE09–11; đạt phạm vi đã test |
| US07 | Must | Cặp đã xác minh có bản ghi thì trả cảnh báo/nguồn; chưa xác minh không kết luận an toàn. | API interactions/analysis; interaction_summary | BE12–19, FE11; đạt logic giả lập, chưa kiểm định y khoa |
| US08 | Should | Tên hồ sơ hợp lệ tạo và thấy trong phiên sở hữu; tên rỗng/quá giới hạn bị từ chối. | GET/POST /api/v1/profiles | BE20–21, FE13; đạt phạm vi đã test |
| US09 | Must | Chỉ thấy lịch sử thuộc phiên mình; phân biệt tra cứu, ảnh bao bì, đơn. | GET /medicines/history/list, /api/v1/history | BE10, BE22, BE30–32, FE06–07; đạt API, UI một phần |
| US10 | Should | Gõ tiền tố hợp lệ có gợi ý phù hợp trong limit; chuỗi rỗng bị từ chối. | GET /api/v1/drugs/suggest | BE09; đạt API |
| US11 | Must | Tên OCR chưa chắc chắn cần đối chiếu; người dùng có thể sửa/xác nhận rồi lưu lại. | medicine_matching_service; PUT /api/v1/history/{id}/medicines | BE24, RX01–04; một phần |
| US12 | Must | Chọn đúng ID ứng viên hợp lệ cập nhật thuốc; ID sai không được coi là xác minh. | api/profiles.py; medicine_matching_service | BE24, BE15; một phần, chưa E2E thao tác chọn |
| US13 | Must | Chỉ hoạt chất đã xác minh dùng cho đối chiếu; liên kết pending không được tự chấp nhận. | medicine_matching_service; ingredient_names | BE07, BE12, BE15, BE18; đạt logic test, xác minh UI một phần |
| US14 | Must | Sửa danh sách thuốc của đơn thuộc phiên mình được lưu; phiên khác không sửa được. | PUT /api/v1/history/{id}/medicines | BE24, BE29; đạt API, chưa E2E sửa từng trường |
| US15 | Must | Sau sửa/xóa danh sách, phân tích mới phản ánh đúng dữ liệu hiện tại; không hiển thị cảnh báo cũ. | POST /api/v1/history/{id}/reanalyze; quick analysis UI | BE24, FE12; một phần, FE12 chưa retest |
| US16 | Should | Chọn nhiều đơn hợp lệ của phiên mình, phân tích cặp liên đơn; từ chối đơn phiên khác/thiếu dữ liệu. | POST /api/v1/interactions/check-multiple-prescriptions | BE27–29, UT08–09, FE07/14; đạt logic API, chưa E2E dữ liệu hợp lệ |
| US17 | Should | Đổi tên hồ sơ của mình, từ chối ID phiên khác. | PATCH /api/v1/profiles/{id} | BE20; đạt API |
| US18 | Should | Gán/bỏ gán đơn phù hợp vào hồ sơ của mình; từ chối dữ liệu phiên khác. | PATCH /api/v1/history/{id}/profile | BE25, BE29; đạt API |
| US19 | Must | Xóa bản ghi của mình và không còn thấy sau tải lại; không xóa bản ghi của phiên khác. | DELETE /medicines/history/{id}, /api/v1/history/{id} | BE10, BE22, BE30; đạt API, chưa E2E UI |
| US20 | Must | Đầu vào sai hoặc dịch vụ lỗi có trạng thái HTTP/thông báo rõ, không trả kết luận tương tác giả. | API, error handling, UI | BE03, BE06, BE33–40, FE08; một phần, cần kiểm thử mạng UI |

Minh chứng: [Test_Report_Final.md](../Test_Report_Final.md) · [test case CSV](../evidence/backend/test_cases.csv) · [test frontend](../evidence/frontend/TEST_REPORT_FRONTEND.md) · [OCR evaluation](../evidence/ocr/OCR_Evaluation.md) · [RTM](../RTM.md). Ưu tiên được phân loại tại đợt bổ sung này, không giả định là thứ tự lịch sử gốc.
