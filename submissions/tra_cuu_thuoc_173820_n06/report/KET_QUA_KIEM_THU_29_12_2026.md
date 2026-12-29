# Kiểm chứng bổ sung ngày 29/12/2026 — ThamThuoc v1.1

**Nhóm:** 173820_n06 · CS-10 · [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60)

**Commit mã nguồn đã kiểm thử:** `7f92e88` (SHA rút gọn theo terminal của nhóm; lệnh commit “fix: synchronize deployment source and resolve regression tests”). Commit bổ sung minh chứng sẽ được tạo sau đó; chỉ thêm tài liệu/log, không thay đổi mã nguồn. Cần ghi SHA đầy đủ của bản nộp cuối trong báo cáo đánh giá và kiểm tra không có thay đổi mã nguồn kể từ commit đã kiểm thử.

## 1. Kết quả thực tế trên Windows

| Hạng mục | Kết quả | Minh chứng |
|---|---|---|
| Backend, 29/12/2026 lúc 21:18 (UTC+7), Python 3.12.5, pytest 9.2.0 | **148/148 lượt test đạt; 0 fail, 0 error, 0 skip; 2 cảnh báo; 14,03 giây** | [Log pytest](evidence/final_20261229/pytest_result.txt), [JUnit XML](evidence/final_20261229/pytest_junit.xml) |
| Line coverage toàn phạm vi cấu hình .coveragerc (bao gồm crawler) | **61,71% (3.585/5.809 dòng)** | [Coverage XML](evidence/final_20261229/coverage.xml) |
| Bảo mật smoke test trong 148 lượt | **4/4 lượt đạt** (2 trường hợp CORS, 2 trường hợp ảnh giả MIME tại hai API upload) | [Log pytest, SEC01/SEC02](evidence/final_20261229/pytest_result.txt); [test source](../src/backend/tests/test_security_smoke.py) |
| Frontend, TypeScript + Vite v6.4.6 | **Build thành công, 1.645 module, 2,99 giây** (thời gian Vite báo, không tính cài thư viện) | [Kết quả build](evidence/final_20261229/frontend_build.txt) |

### Cách đo và tái lập

- Backend: chạy `python scripts/verify_final.py --output <thư_mục_ngoài_repo>` tại gốc thư mục nhóm, bằng Python đã cài thư viện từ README. Script gọi pytest trên `src/backend/tests/`, với fixture SQLite giả lập và mô phỏng dịch vụ ngoài, không cần gửi ảnh bệnh nhân thật. N=148 lượt kiểm thử. Coverage là tỷ lệ dòng mã được thực thi, **không phải** độ chính xác OCR. Cấu hình đo gồm cả crawler chưa phủ; local OCR và một số schema/utility chưa được phủ đầy đủ.
- Frontend: tại `src/frontend`, chạy `npm ci` rồi `npm run build`. Đây là kiểm tra khả năng biên dịch và đóng gói, không phải bộ test UI/E2E. Lỗi thiếu `tsc` ở lần đầu đã được xử lý bằng cách cài dependency.
- Log và XML do thành viên cung cấp; đã ẩn đường dẫn máy cục bộ/hostname. Không thay đổi kết quả test. File build được chép từ terminal do thành viên cung cấp. Hai cảnh báo deprecation không gây lỗi test.

## 2. Nội dung khắc phục và kiểm chứng

- Đồng bộ source runtime backend/frontend từ bản triển khai vào bài nộp; bổ sung logo.
- Áp dụng kiểm tra nội dung ảnh tải lên bằng Pillow trước khi xử lý/lưu và sửa đọc ngày kê dạng dd/mm/yyyy và dd-mm-yyyy.
- Điều chỉnh fixture của test cũ để không khởi tạo ứng dụng/CSDL thật sớm; chọn rõ chế độ Ollama cục bộ khi kiểm thử nhánh đó; đồng bộ kỳ vọng migration và quy tắc xác nhận tên gần giống (giữ yêu cầu người dùng xác nhận).
- Kiểm thử liên quan: [API danh mục](../src/backend/tests/test_catalog.py), [lịch sử/hồ sơ và cách ly phiên](../src/backend/tests/test_history_profiles.py), [OCR/AI](../src/backend/tests/test_ocr_ai.py), [logic dịch vụ](../src/backend/tests/test_services.py), [test bảo mật](../src/backend/tests/test_security_smoke.py), [fixture](../src/backend/tests/conftest.py).

## 3. Giới hạn và sử dụng số liệu

Kết quả trên là lần chạy backend và build mới nhất do nhóm cung cấp, thay cho số liệu backend/build cũ khi mô tả trạng thái cuối. Các log 99/99 và 103/103 ngày 16/12 được giữ làm minh chứng lịch sử, không được cộng vào 148 test. Chưa có số liệu retest OCR trên tập ảnh mới, chưa đánh giá lâm sàng, chưa có retest FE12 tương tác trình duyệt, chưa xác nhận health online tại lần chạy này hoặc CI pytest/build trên PR. Không suy diễn từ build thành công rằng toàn bộ chức năng frontend đã pass. Số liệu khảo sát và OCR lịch sử giữ nguyên theo báo cáo tương ứng.

## 4. Vị trí minh chứng theo chuẩn

- Kiểm thử tự động logic lõi và coverage: mục 1, file log/JUnit/coverage; [bộ test](../src/backend/tests/).
- Bảo mật: mục 1 và [bảng kiểm bảo mật](SECURITY_API_SUPPLEMENT.md), [test SEC01/SEC02](../src/backend/tests/test_security_smoke.py).
- Frontend: mục 1. Chưa thay thế [báo cáo kiểm thử thủ công](evidence/frontend/TEST_REPORT_FRONTEND.md).
- CI và health: chưa có minh chứng mới trong gói này. Không dùng gói này để khẳng định CI chạy tự động.
