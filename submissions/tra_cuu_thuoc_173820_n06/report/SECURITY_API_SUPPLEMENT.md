# Bổ sung bảo mật, phân quyền và hợp đồng lỗi — ThamThuoc v1.1

Phạm vi: rà mã backend đã cung cấp và bộ test ngày 16/12/2026, không thay cho pentest hoặc xác nhận commit triển khai. Tài liệu ngày 29/12/2026; [báo cáo bảo mật gốc](Security_AI_Evaluation.md).

## 1. Ma trận quyền truy cập

Sản phẩm **không có đăng nhập tài khoản, không có quản trị viên ứng dụng**. A và B là hai phiên trình duyệt độc lập, cùng vai trò người dùng. Không cần tài khoản/mật khẩu demo. A và B tự tạo hồ sơ giả, không nhập thông tin sức khỏe thật. Token phiên ngẫu nhiên là bí mật truy cập, không phải xác thực danh tính; mất hoặc lộ token làm mất/ảnh hưởng quyền truy cập tương ứng. IP không phải khóa phân quyền.

| Chức năng/dữ liệu | Phiên A | Phiên B | Không có token hợp lệ | Kiểm tra máy chủ/minh chứng |
|---|---|---|---|---|
| Health, Swagger/OpenAPI | Đọc | Đọc | Đọc | `main.py`; BE01–02 |
| Tra cứu thuốc, gợi ý tên, chi tiết, cùng hoạt chất | Đọc danh mục chung | Đọc danh mục chung | 401 tại API dùng get_db | `api/drug.py`, `api/entry.py`, `database/database.py`; BE03–09 |
| Lịch sử tra cứu A | Xem/xóa | Không xem/xóa | 401 | `api/drug.py` lọc owner; BE10 |
| Phân tích đơn/bao bì, nhập tay | Tạo bản ghi của A | Tạo bản ghi của B | 401 | `api/ocr.py`, `api/entry.py`; BE22, BE30–37 |
| Xem/xóa lịch sử và ảnh của A | Có | Không | 401 | `api/ocr.py`, lớp session/mô hình; BE22, BE30 |
| Hồ sơ A: tạo/xem/đổi tên/xóa/gán đơn | Có với dữ liệu của mình | Không với dữ liệu A | 401 | `api/profiles.py`, session owner; BE20–21, BE25–29 |
| Sửa đơn A, phân tích lại, kiểm tra nhiều đơn A | Có với bản ghi hợp lệ của mình | Không với dữ liệu A | 401 | `api/profiles.py`, `api/ocr.py`; BE24, BE27–29 |
| Gợi ý chỉ định thuốc của đơn A | Theo yêu cầu, nếu đủ căn cứ | Không với đơn A | 401 | `api/ocr.py`, `disease_hint_service.py`; BE38–40 (mock) |
| Quản trị người dùng/danh mục bằng UI | Không có | Không có | Không có | Ngoài phạm vi MVP |

Endpoint truy cập bản ghi của phiên khác thường trả 404, tránh xác nhận ID tồn tại. Đối chiếu source: [database.py](../src/backend/database/database.py), [models.py](../src/backend/database/models.py), [profiles.py](../src/backend/api/profiles.py), [ocr.py](../src/backend/api/ocr.py); [test lịch sử/hồ sơ](../src/backend/tests/test_history_profiles.py). Các quyền chưa được thử riêng trên UI vẫn không được ghi là đã E2E.

## 2. OWASP rút gọn

| Rủi ro | Biện pháp và bằng chứng | Rủi ro còn lại/trạng thái |
|---|---|---|
| Kiểm soát truy cập/IDOR | Token 64 hex chữ thường; owner băm SHA-256; query giới hạn owner; BE03, BE10, BE20, BE22, BE29–30 | Test dữ liệu giả đạt; chưa đánh giá mọi endpoint/phiên trên cloud; lộ token vẫn gây truy cập trái phép |
| Injection SQL/XSS | SQLAlchemy, bind params; BE11 dùng chuỗi bất thường; React hiển thị dữ liệu | Đã kiểm thử phạm vi SQL; chưa test XSS có hệ thống, không khẳng định loại bỏ injection |
| Xác thực và bí mật | Không tài khoản/mật khẩu; key Groq lấy từ môi trường máy chủ; không commit .env | Không đồng nghĩa xác thực danh tính; rà tất cả lịch sử Git, rotate nếu từng lộ thật |
| Cấu hình sai/CORS, HTTPS | CORS origin cấu hình, SEC01a/b; demo URL HTTPS | Đã thử trên cấu hình test, chưa xác nhận cấu hình cloud cuối |
| Tệp tải lên | MIME, giới hạn 15 MB; bản vá xác minh nội dung ảnh; SEC02a/b trước/sau | 103/103 trên bản sao vá; cần kiểm chứng mã cuối; chưa đo ảnh giải nén lớn/rate limit |
| Thành phần dễ tổn thương | requirements và package-lock quản lý phụ thuộc | Chưa có quét dependency được xác nhận tại SHA cuối; kiểm tra npm audit/pip-audit khi có mạng |
| Dữ liệu nhạy cảm và lỗi | Chỉ dùng dữ liệu giả; hạn chế raw OCR, phân tách lịch sử; lỗi HTTP có xử lý | AI cloud nhận ảnh đầu vào; chưa bảo đảm ẩn danh trước gửi, retention hoặc thông báo lỗi không lộ nội bộ ở mọi nhánh |

[Log bảo mật sau vá](evidence/security/security_after_pytest.txt) · [bản vá](evidence/security/fix_upload_validation.patch) · [test tổng hợp](Test_Report_Final.md). Không coi bảng này là chứng nhận OWASP đầy đủ.

## 3. Hợp đồng lỗi thực tế

API FastAPI có dạng thông dụng `{"detail":"Thông báo lỗi"}` cho HTTPException; lỗi xác thực đầu vào tự động 422 dùng `{"detail":[...]}` với danh sách vị trí/trường và thông báo. Không phải mọi lỗi đều cùng kiểu chuỗi; chưa có đối tượng code/message/error_id thống nhất toàn hệ thống. Health không ready có JSON trạng thái riêng (main.py). Frontend phải xử lý cả detail chuỗi/danh sách và lỗi mạng; không diễn giải lỗi thành kết quả y khoa.

| HTTP | Tình huống điển hình | Endpoint/test hoặc mã nguồn |
|---|---|---|
| 400 | MIME/ảnh rỗng hoặc dữ liệu nghiệp vụ không hợp lệ | BE33; api/ocr.py |
| 401 | Thiếu hoặc sai định dạng token phiên | BE03; database/database.py |
| 404 | Không thấy thuốc/hồ sơ/lịch sử hoặc bản ghi không thuộc phiên | BE07–08, BE10, BE20, BE29 |
| 413 | Tệp ảnh vượt 15 MB | BE34; api/ocr.py |
| 422 | Tham số phân trang/tên không hợp lệ, body thiếu trường | BE06, BE21, BE23 |
| 500 | Lỗi xử lý OCR hoặc dịch vụ/logic nội bộ | BE35–37; api/ocr.py — một số nhánh trả str(exception), cần thu gọn trước khi công khai |
| 503 | Không tạo được gợi ý AI hoặc hệ thống chưa ready | BE40; api/ocr.py; main.py /health |

Ví dụ định dạng minh họa từ mã: GET /medicines thiếu token có HTTP 401, body `{"detail":"Missing or invalid browser session"}`. Đây là hợp đồng được kiểm tra qua BE03; không phải log của demo cloud mới. [Bộ test catalog](../src/backend/tests/test_catalog.py), [OpenAPI](architecture/openapi.json), [hướng dẫn OpenAPI](architecture/OpenAPI_Guide.md).

**Hướng cải tiến:** tạo envelope lỗi thống nhất và mã nghiệp vụ, log chi tiết ở server nhưng không trả traceback/thông tin nội bộ cho client; kiểm thử contract và frontend khi thay schema. Chưa thay API schema trong bản bổ sung tài liệu để tránh phá tương thích.
