# Hồ sơ bổ sung theo bộ chuẩn 29/12/2026 — ThamThuoc v1.1

Nhóm 173820_n06 (CS-10) · [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60).

Tài liệu này bổ sung cho báo cáo công khai đã ẩn danh; không thay thế bản report DOCX/PDF riêng nộp Teams/Drive. Mốc commit trước đợt bổ sung: `78db1fa7c0c40f2af4afb58e336c1d20482880d0` do nhóm cung cấp. SHA chấm phải lấy sau lần push cuối. Không công bố MSSV, email, dữ liệu bệnh nhân hoặc secret.

## 1. Kiến trúc, yêu cầu và nghiệm thu

- [Toàn bộ 31 sơ đồ Draw.io](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing): tab đánh số 1–31; C4 C1–C3, Use Case, ERD, DFD, Class, Sequence, Deployment và các luồng nghiệp vụ. Cần kiểm tra quyền xem ẩn danh.
- [ADR (3 quyết định hồi cứu)](architecture/ADR.md), [ERD v1.1](architecture/Database_v1_1.md), [OpenAPI](architecture/openapi.json).
- [RTM đầy đủ](RTM.md), [tiêu chí chấp nhận và ưu tiên kiểm chứng](architecture/Acceptance_Criteria_v1_1.md); bảng rút gọn trong README mục 2 và report riêng.
- [Hợp đồng lỗi và bảng phân quyền](SECURITY_API_SUPPLEMENT.md).

## 2. Số liệu và phạm vi

| Minh chứng kết quả | Kết quả thực tế | Giới hạn |
|---|---|---|
| [Backend ngày 16/12](evidence/backend/pytest_after.txt) · [coverage](evidence/backend/coverage_after.xml) | 99/99 lượt pytest đạt, 60,8% line coverage (4,72 s trên bản sao kiểm thử Linux) | DB giả lập, mock dịch vụ ngoài; không phải số đo mới tại SHA chấm |
| [Security sau vá](evidence/security/security_after_pytest.txt) | 103/103 lượt đạt (1,69 s; 99 nền + 4 bổ sung) | Bản sao đã vá; cần xác nhận tích hợp và chạy lại, chưa đo lại coverage |
| [Frontend](evidence/frontend/TEST_REPORT_FRONTEND.md) | 14/15 ca đạt | FE12 còn lỗi kết quả cũ sau xóa thuốc; bản vá chưa được xác nhận retest |
| [OCR](evidence/ocr/OCR_Evaluation.md) | 4 ảnh khác nhau, 9/13 tên đúng, recall 69,2%; precision 81,8%; F1 75,0% | Mẫu nhỏ; chưa đánh giá lâm sàng; chưa chứng minh cải thiện sau thay đổi |
| [Survey](Survey_Report.md) · [CSV](evidence/survey/survey_summary.csv) | N=24, hài lòng tổng thể 22/24 (91,7%), 4,17/5 | Tự báo cáo; không đại diện toàn bộ người dùng |

Không đăng nhập, không có chức năng admin; người dùng phiên A và B có cùng quyền chức năng nhưng dữ liệu lịch sử/hồ sơ được cách ly theo token phiên. Không tự chẩn đoán, kê đơn hoặc thay thế tư vấn y tế. OCR sai: kiểm tra và chỉnh thủ công; FE12: chạy kiểm tra lại sau thay đổi danh sách; lỗi/quota AI: nhập tay hoặc thử lại; không có bản ghi tương tác không đồng nghĩa an toàn.

## 3. Kiểm chứng phiên bản cuối

- [README](../README.md) có hướng dẫn cài cấu hình, chạy và test; `scripts/run_local.py` mở backend và frontend bằng một lệnh sau cài đặt; `scripts/verify_final.py` chạy pytest với fixture giả, ghi log/XML và có tùy chọn build frontend, lấy metric health.
- [Mẫu CI](evidence/ci/ci-thamthuoc.example.yml) cần quản trị repo cho phép cài tại .github/workflows; không tự coi đây là CI đang chạy. CI validator môn học trên PR #60 không đồng nghĩa đã chạy đầy đủ pytest/build.
- Trước nộp: xác nhận mã thành viên trong submission.json là hai mã tv*, validator, PR CI, link demo/Draw.io/dữ liệu, không lộ secret hoặc dữ liệu cá nhân kể cả lịch sử; xác nhận bản Teams/Drive cùng nội dung và SHA. Các file riêng có thông tin cá nhân không chép vào GitHub.
- [AI_USAGE](../AI_USAGE.md) có nhật ký, lỗi AI, kiểm chứng và đối chiếu commit; [CONTRIBUTIONS](../CONTRIBUTIONS.md) có vai trò; [PHAN_BIEN](../PHAN_BIEN.md) trả lời phản biện.
