# Bổ sung minh chứng theo bộ chuẩn 29/12/2026 — ThamThuoc v1.1

**Nhóm 173820_n06 · CS-10 · [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60)**

Tài liệu tổng hợp minh chứng bổ sung theo mức Đạt và Xuất sắc. Phạm vi chức năng, hướng dẫn cài đặt, sử dụng và truy vết rút gọn được trình bày trong [README](../README.md).

## 1. Kiến trúc, thiết kế và yêu cầu

| Hạng mục | Minh chứng | Phạm vi thực hiện |
|---|---|---|
| C4 mức 1–3 và sơ đồ hệ thống | [Draw.io — 31 tab](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) · [Kiến trúc](architecture/architecture.md) | C4 Context, Container, Component backend; Use Case, ERD, DFD, Class, Sequence, Deployment và luồng nghiệp vụ. |
| ADR | [ADR.md](architecture/ADR.md) | 3 quyết định: OCR Groq/cloud, quan hệ thuốc–hoạt chất, token phiên. |
| Truy vết và tiêu chí chấp nhận | [SRS](architecture/SRS%20v1.0.md) · [RTM](RTM.md) · [Acceptance Criteria](architecture/Acceptance_Criteria_v1_1.md) | Yêu cầu có mã, ưu tiên, API/thiết kế, kiểm thử và trạng thái. |
| ERD, API và lỗi | [ERD v1.1](architecture/Database_v1_1.md) · [OpenAPI](architecture/openapi.json) · [Bổ sung bảo mật/API](SECURITY_API_SUPPLEMENT.md) | Mô hình ORM/migration, REST API và thông báo lỗi; chưa chuẩn hóa toàn bộ lỗi nghiệp vụ hoặc xác nhận schema production tại SHA chấm. |

## 2. Kiểm thử và khảo sát

**Phiên bản mã nguồn kiểm thử:** `7f92e88`. **Commit bổ sung minh chứng:** `57fc837046ab83d0fd3a967945c39ab0655a91bf`.

| Tiêu chí | Kết quả | Minh chứng |
|---|---|---|
| Backend, 29/12/2026 | **148/148 lượt đạt**, 0 fail/error/skip; 2 cảnh báo, 14,03 giây | [Pytest](evidence/final_20261229/pytest_result.txt) · [JUnit](evidence/final_20261229/pytest_junit.xml) |
| Line coverage | **61,71% (3.585/5.809 dòng)** | [Coverage](evidence/final_20261229/coverage.xml) |
| Bảo mật smoke | 4/4 lượt đạt trong tổng 148 | [Security](Security_AI_Evaluation.md) · [Bảng kiểm OWASP](SECURITY_API_SUPPLEMENT.md) |
| Frontend build, 29/12 | Vite 6.4.6, 1.645 module, 2,99 giây; build đạt | [Build log](evidence/final_20261229/frontend_build.txt) |
| Frontend thủ công, 16/12 | 14/15 ca đạt; FE12 chưa retest | [Test UI](evidence/frontend/TEST_REPORT_FRONTEND.md) |
| OCR, 16/12 | 4 ảnh khác nhau; đúng 9/13 tên thuốc; recall 69,2%, precision 81,8%, F1 75,0% | [OCR Evaluation](evidence/ocr/OCR_Evaluation.md) |
| Khảo sát, 16/12 | N=24; 22/24 hài lòng hoặc rất hài lòng (91,7%); điểm tổng thể 4,17/5 | [Survey Report](Survey_Report.md) · [CSV](evidence/survey/survey_summary.csv) |

Backend dùng SQLite giả lập và mô phỏng dịch vụ ngoài. Coverage tính dòng mã được thực thi, bao gồm crawler chưa được phủ; không phải độ chính xác OCR. Frontend build không thay thế kiểm thử UI. Khảo sát và OCR sử dụng tập mẫu nhỏ. Số liệu 99/99 và 103/103 ngày 16/12 được lưu trong minh chứng lịch sử, không cộng vào 148 lượt.

Chi tiết phương pháp và kết quả: [Kiểm chứng 29/12](KET_QUA_KIEM_THU_29_12_2026.md) · [Test Report Final](Test_Report_Final.md).

## 3. Bảo mật, vận hành và AI

| Hạng mục | Minh chứng | Phạm vi và giới hạn |
|---|---|---|
| Kiểm soát truy cập, OWASP | [Security & AI Evaluation](Security_AI_Evaluation.md) · [Ma trận quyền và bảo mật](SECURITY_API_SUPPLEMENT.md) | Token phiên, owner_id, CORS và kiểm tra nội dung ảnh. Không có đăng nhập/admin; chưa audit toàn diện. |
| CI và health check | [Mẫu CI](evidence/ci/ci-thamthuoc.example.yml) · [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60) · [Health](https://thamthuoc-deploy.onrender.com/health) · [Query plan](evidence/database/query_plan.txt) | Có script kiểm chứng local và endpoint health; mẫu CI chưa kích hoạt; chưa có log CI pytest/build hoặc số liệu health mới tại SHA chấm. |
| Khai báo AI | [AI_USAGE](../AI_USAGE.md) · [OCR Evaluation](evidence/ocr/OCR_Evaluation.md) | Công cụ, nhiệm vụ, kiểm chứng, hạn chế và lỗi AI đã ghi nhận; không dùng LLM quyết định tương tác. |
| Phân công và phản biện | [CONTRIBUTIONS](../CONTRIBUTIONS.md) · [PHAN_BIEN](../PHAN_BIEN.md) · [Review N28](ReviewCheo_N28.md) | Phân công theo mã thành viên; 3 câu phản biện; review demo/mã nguồn N28, chưa chạy độc lập. |

## 4. Giới hạn và hướng phát triển

Xem [lỗi và giới hạn đã biết](../README.md#25-giới-hạn-và-lỗi-đã-biết). Ưu tiên cải thiện OCR, retest FE12, tối ưu tốc độ/dark mode và mở rộng kiểm thử, bảo mật. Chưa có số đo sau cải tiến từ khảo sát hoặc kiểm định lâm sàng.
