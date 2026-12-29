# ThamThuoc v1.1 — Hệ thống hỗ trợ tra cứu thuốc và phân tích đơn thuốc

**CS-10 · Nhóm 173820_n06 · Lớp 173820**

ThamThuoc là ứng dụng web hỗ trợ người dùng tra cứu thông tin thuốc, nhận diện thuốc từ hình ảnh, đọc đơn thuốc và rà soát tương tác dựa trên cơ sở dữ liệu tham chiếu. Kết quả mang tính tham khảo, không thay thế tư vấn của bác sĩ hoặc dược sĩ.

**[Truy cập ứng dụng](https://thamthuoc.vercel.app/)** · [Trang tổng hợp sản phẩm](https://thamthuoc.my.canva.site/) · [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60) · [Cài đặt và chạy](#4-cài-đặt-và-sử-dụng)

## 1. Giới thiệu sản phẩm

### 1.1. Bài toán và chức năng

Người dùng phổ thông có thể gặp khó khăn khi đọc tên thuốc, hàm lượng, cách dùng trên đơn thuốc và đối chiếu thông tin giữa nhiều thuốc. ThamThuoc cung cấp các chức năng:

- **Tra cứu theo tên:** tìm kiếm, gợi ý, xem thông tin chi tiết và thuốc cùng hoạt chất.
- **Tra cứu bằng hình ảnh:** nhận diện tên thuốc trên bao bì, vỉ, chai hoặc nhãn và đối chiếu danh mục.
- **Phân tích đơn thuốc:** đọc ảnh đơn bằng OCR/AI, nhập thủ công, chỉnh sửa hoặc xác nhận thuốc và phân tích lại.
- **Rà soát tương tác:** kiểm tra tương tác và trùng hoạt chất dựa trên danh mục, luật nghiệp vụ và hoạt chất đã xác minh; thông báo khi thiếu dữ liệu.
- **Lịch sử và hồ sơ:** lưu và phân loại lịch sử theo phiên trình duyệt, quản lý nhiều đơn và rà soát tương tác liên đơn.
- **Gợi ý nhóm chỉ định:** tham khảo công dụng của thuốc đã đối chiếu bằng AI, không chẩn đoán bệnh.

Phiên bản v1.1 cải tiến giao diện sáng/tối, bố cục kết quả, thao tác chỉnh sửa và lựa chọn sản phẩm, trình bày cảnh báo và phân loại lịch sử.

### 1.2. Demo và tài liệu trình diễn

| Nội dung | Liên kết |
|---|---|
| Website | [thamthuoc.vercel.app](https://thamthuoc.vercel.app/) |
| Trang tổng hợp sản phẩm | [ThamThuoc](https://thamthuoc.my.canva.site/) |
| Video demo | [Desktop](https://drive.google.com/file/d/1d3SoJ5G4BDEb3Iatj8pakIBBVAFskzay/view?usp=sharing) · [Mobile](https://drive.google.com/file/d/1rBR1glyW_p8lCGiQtu-D66c3U5J4shd9/view?usp=sharing) |
| Hướng dẫn sử dụng | [HDSD](https://www.canva.com/design/DAHdKpqm4bY/AXYogWp8ATDlWhix_N_VyA/edit) |
| Backend / API | [Render](https://thamthuoc-deploy.onrender.com/) · [Swagger](https://thamthuoc-deploy.onrender.com/docs) · [OpenAPI JSON](https://thamthuoc-deploy.onrender.com/openapi.json) · [Health](https://thamthuoc-deploy.onrender.com/health) |
| Sơ đồ hệ thống | [Draw.io — 31 sơ đồ](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) |
| Khảo sát | [Google Forms](https://forms.gle/hTaw1T8yVAW5DXkh7) · [Báo cáo](report/Survey_Report.md) |
| Mã nguồn triển khai | [thamthuoc-deploy](https://github.com/kanzz236/thamthuoc-deploy) |

### 1.3. Tài khoản demo

**Hệ thống không yêu cầu đăng nhập.** Hồ sơ là nhóm đơn thuốc, không phải tài khoản xác thực.

| Vai trò | Tên đăng nhập | Mật khẩu | Cách sử dụng |
|---|---|---|---|
| Người dùng | Không áp dụng | Không áp dụng | Truy cập website, tìm kiếm `Paracetamol` hoặc tạo hồ sơ giả `Demo 01` để thử nhập đơn. |
| Quản trị viên | Không có trong MVP | Không áp dụng | Không có màn hình quản trị riêng. |

Frontend tự tạo token phiên để phân tách lịch sử/hồ sơ. Danh mục thuốc có sẵn sau khi khôi phục cơ sở dữ liệu; hồ sơ demo sử dụng dữ liệu giả.

## 2. Phạm vi, kiểm thử và đánh giá

### 2.1. Đã làm / chưa làm

| Trạng thái | Nội dung |
|---|---|
| Đã làm | Tra cứu theo tên/ảnh, xem chi tiết và thuốc cùng hoạt chất, OCR đơn thuốc, nhập và sửa đơn, đối chiếu danh mục, rà soát tương tác/trùng hoạt chất, hồ sơ, lịch sử và rà soát liên đơn. |
| Đã làm | React–FastAPI–SQLite, tích hợp Groq Vision, giao diện sáng/tối, thông báo tiến trình và lỗi, demo Vercel/Render. |
| Đã làm | Bộ test backend, frontend build, kiểm thử UI thủ công, đánh giá OCR, khảo sát N=24, SRS/RTM, 31 sơ đồ Draw.io, OpenAPI, bảo mật/AI và phản biện. |
| Làm một phần | OCR còn sai/sót/trùng dòng; FE12 chưa được retest trên trình duyệt; tối ưu tốc độ và khả năng đọc dark mode. |
| Chưa làm | Xác thực tài khoản, phân quyền nhiều vai trò, lưu trữ bền vững trên cloud, load test, E2E tự động, CI pytest/build đã được kích hoạt, audit bảo mật chuyên sâu và kiểm định lâm sàng. |
| Ngoài phạm vi | Tra cứu theo triệu chứng, chẩn đoán, kê đơn tự động hoặc lựa chọn phác đồ điều trị. |

### 2.2. Kết quả kiểm thử

| Hạng mục | Kết quả | Minh chứng |
|---|---|---|
| Backend (29/12/2026) | **148/148 lượt đạt**, 0 fail/error/skip, 2 cảnh báo; 14,03 giây | [Pytest](report/evidence/final_20261229/pytest_result.txt) · [JUnit XML](report/evidence/final_20261229/pytest_junit.xml) |
| Line coverage | **61,71% (3.585/5.809 dòng)** | [Coverage XML](report/evidence/final_20261229/coverage.xml) |
| Bảo mật smoke (29/12) | **4/4 lượt đạt**, nằm trong tổng 148 | [SEC01/SEC02](report/evidence/final_20261229/pytest_result.txt) · [Security](report/Security_AI_Evaluation.md) |
| Frontend build (29/12) | **Thành công**, Vite 6.4.6, 1.645 module, 2,99 giây | [Build log](report/evidence/final_20261229/frontend_build.txt) |
| Frontend thủ công (16/12) | **14/15 ca đạt (93,3%)**; FE12 chưa retest | [Test report frontend](report/evidence/frontend/TEST_REPORT_FRONTEND.md) |
| OCR (16/12) | 4 ảnh khác nhau, đúng 9/13 tên; recall 69,2%; precision 81,8%; F1 75,0% | [OCR Evaluation](report/evidence/ocr/OCR_Evaluation.md) · [CSV](report/evidence/ocr/ocr_cases.csv) |

**Phương pháp:** Backend chạy trên Windows, Python 3.12.5 với SQLite giả lập và mock dịch vụ ngoài. Coverage tính theo dòng mã trong phạm vi cấu hình `.coveragerc`, bao gồm cả crawler chưa phủ. Frontend build kiểm tra biên dịch và đóng gói; 15 ca UI thủ công chạy trên Chrome Desktop. OCR đối chiếu tên thuốc trước chỉnh sửa (13 dòng thực tế, 11 dòng trả về, 9 tên đúng); kết quả trên tập ảnh nhỏ, không đại diện mọi loại đơn thuốc.

Ngày 16/12, bộ test backend ghi nhận 99/99 lượt đạt, coverage 60,8%; bản sao sau vá bảo mật đạt 103/103. Đây là minh chứng lịch sử, không cộng vào lần chạy 148 lượt ngày 29/12.

**Phiên bản kiểm chứng:** mã nguồn `7f92e88`; commit bổ sung minh chứng `57fc837046ab83d0fd3a967945c39ab0655a91bf`. Xem [báo cáo kiểm thử 29/12](report/KET_QUA_KIEM_THU_29_12_2026.md) và [báo cáo kiểm thử 16/12](report/Test_Report_Final.md). Kết quả không khẳng định SHA demo online, kiểm thử CI hoặc độ chính xác lâm sàng.

### 2.3. Khảo sát người dùng

Khảo sát qua Google Forms, tổng hợp ngày 16/12/2026: **N = 24**, 8 tiêu chí Likert từ 1 đến 5 và 6 góp ý tự do.

| Tiêu chí | Điểm trung bình / 5 |
|---|---:|
| Giao diện | 4,33 |
| Tra cứu thuốc | 4,29 |
| OCR | 4,04 |
| Đối chiếu thuốc | 4,17 |
| Kiểm tra tương tác | 4,17 |
| Tốc độ | 3,75 |
| Độ tin cậy cảm nhận | 4,17 |
| Hài lòng tổng thể | **4,17** |

**22/24 người (91,7%)** hài lòng hoặc rất hài lòng tổng thể (mức 4–5/5). Người dùng đánh giá tốt giao diện và nhận diện bao bì. Tốc độ phân tích đơn và khả năng đọc dark mode là các vấn đề ưu tiên cải thiện. Khảo sát phản ánh cảm nhận của mẫu nhỏ; chưa đo lại hiệu quả sau cải tiến.

[Báo cáo khảo sát](report/Survey_Report.md) · [Biểu đồ](report/evidence/survey/survey_chart.webp) · [CSV tổng hợp](report/evidence/survey/survey_summary.csv) · [Góp ý ẩn danh](report/evidence/survey/survey_feedback.csv)

### 2.4. Truy vết yêu cầu

Bản rút gọn của [RTM đầy đủ](report/RTM.md) sử dụng mã yêu cầu trong SRS; các luồng cốt lõi được ưu tiên Must.

| Yêu cầu (Must) | Tiêu chí chấp nhận | Màn hình / API | Kiểm thử | Trạng thái |
|---|---|---|---|---|
| UC-01 · FR-01–02, 33 | Tìm tên, gợi ý, trả danh sách hoặc không có kết quả | GET /medicines; GET /api/v1/drugs/suggest | BE04–06, BE09; FE03, FE05, FE10 | Đã xong trong test |
| UC-02/04 · FR-03–04 | Xem chi tiết và thuốc cùng hoạt chất | GET /medicines/{id}; /detail-with-alternatives | BE07–08; FE04 | API đạt; UI cùng hoạt chất chưa thử riêng |
| UC-03 · FR-05–07 | Nhận diện bao bì, đối chiếu ứng viên | POST /api/v1/medicines/identify-by-image | BE32–34; UT06, UT16; FE08 | Một phần; chưa đánh giá tập ảnh bao bì |
| UC-05 · FR-08–13 | Trích xuất thuốc, đánh dấu trường thiếu/sai | POST /api/v1/ocr/scan | BE30–34; RX01–04 | Một phần; 9/13 tên đúng |
| UC-06 · FR-14–15, 26 | Nhập/sửa/xóa và cập nhật kết quả | POST /api/v1/prescriptions/manual; PUT /api/v1/history/{id}/medicines; POST /api/v1/history/{id}/reanalyze | BE22–24, BE29; FE09, FE12 | Một phần; FE12 chưa retest |
| UC-07 · FR-16–20, 35 | Rà soát theo hoạt chất, báo trùng và thiếu dữ liệu | POST /api/v1/interactions/analyze | BE12–19; UT10, UT14; FE11 | Đạt trên dữ liệu kiểm thử |
| UC-08 · FR-21, 27–31 | Tạo hồ sơ, gán đơn, rà soát liên đơn | /api/v1/profiles; POST /api/v1/interactions/check-multiple-prescriptions | BE20–29; FE07, FE13–14 | Một phần; chưa thử E2E liên đơn đầy đủ |
| UC-09 · FR-22–26 | Xem/xóa lịch sử đúng phiên | /medicines/history/list; /api/v1/history | BE10, BE22, BE29–30; FE06–07 | API đạt; UI xóa chưa thử đủ |
| FR-32–34 · NFR-18–22, 26 | Kiểm tra đầu vào, token, báo lỗi và health | API validation; GET /health | BE01–03, BE11, BE33–37; SEC01–02 | Smoke bảo mật đạt; chưa audit/cloud test |

[SRS](report/architecture/SRS%20v1.0.md) · [User Stories](report/architecture/user_stories.md) · [BDD](report/architecture/BDD_Scenarios.md) · [Tiêu chí chấp nhận](report/architecture/Acceptance_Criteria_v1_1.md) · [Test case CSV](report/evidence/backend/test_cases.csv)

### 2.5. Giới hạn và lỗi đã biết

| Giới hạn | Ảnh hưởng và cách tránh tạm thời |
|---|---|
| OCR sai, thiếu hoặc trùng dòng | Đối chiếu ảnh gốc, sửa thông tin, xác nhận sản phẩm rồi phân tích lại. |
| FE12 — kết quả kiểm tra nhanh cũ sau khi xóa thuốc | Chạy lại kiểm tra sau khi thay đổi danh sách; [bản vá](report/evidence/frontend/FE12_Retest.md) chưa được retest trên trình duyệt. |
| Tốc độ, cold start Render, timeout/quota Groq | Có thể chờ lâu hoặc không nhận diện được; dùng nhập thủ công khi OCR không khả dụng. |
| Một số chữ dark mode khó đọc | Chuyển sang giao diện sáng nếu cần. |
| Lịch sử theo phiên, SQLite trên cloud miễn phí | Không đồng bộ đa thiết bị; có thể mất dữ liệu khi restart/redeploy. Chỉ dùng dữ liệu mẫu. |
| Danh mục tương tác chưa đầy đủ | Không có bản ghi tương tác không đồng nghĩa an toàn; không tự thay đổi thuốc. |
| Kiểm thử và bảo mật | Chưa có đo tải/p95, bộ E2E đầy đủ, audit sâu hoặc kiểm định lâm sàng. |

## 3. Kiến trúc và công nghệ

**[Bộ 31 sơ đồ Draw.io](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing)** — đánh số 1–31 trong cùng một file, gồm sơ đồ hệ thống, chức năng, Use Case, ERD, C4 mức 1–3, DFD, Class, Deployment, Sequence và các luồng nghiệp vụ. Có thể mở file tải về bằng [diagrams.net](https://app.diagrams.net/).

```mermaid
flowchart TD
    U[Người dùng] --> FE["React / TypeScript · Vercel"]
    FE <-->|REST API| BE["FastAPI · Render"]
    BE <-->|Ảnh đơn / bao bì| OCR["Groq Vision API"]
    OCR --> P["Parser và chuẩn hóa"]
    BE --> P
    P --> M["Đối chiếu thuốc / hoạt chất"]
    M <--> DB[("SQLite · Danh mục, tương tác, lịch sử, hồ sơ")]
    M --> I["Rà soát tương tác theo luật và CSDL"]
    I <--> DB
    I --> BE
    BE <--> DB
    M --> H["Gợi ý nhóm chỉ định (tùy chọn)"]
    H <--> OCR
    H --> BE
```

| Thành phần | Công nghệ |
|---|---|
| Frontend | React 18, TypeScript 5.6, Vite 6, Tailwind CSS 3.4, Axios, Lucide React |
| Backend | Python 3.12, FastAPI, Uvicorn, Pydantic |
| Database | SQLite, SQLAlchemy 2.x |
| OCR/AI | Groq Vision API, `qwen/qwen3.8-27b` theo cấu hình; tùy chọn local PaddleOCR, Ollama, Qwen2.5:3b |
| Xử lý | RapidFuzz, Pillow, Requests, parser và quy tắc nghiệp vụ |
| Kiểm thử | pytest, pytest-cov, HTTPX/FastAPI TestClient, TypeScript/Vite |
| Triển khai | Vercel, Render, Git/GitHub |

Backend điều phối OCR, chuẩn hóa, đối chiếu danh mục, xác minh hoạt chất, phân tích tương tác và lưu lịch sử. Frontend nhận input, gọi API và hiển thị kết quả. AI không tự quyết định tương tác hoặc tạo bản ghi tương tác.

### 3.1. Thiết kế hệ thống

- **C4:** C1 mô tả người dùng và hệ thống ngoài; C2 mô tả frontend, backend, SQLite và OCR; C3 mô tả router, services và tầng dữ liệu backend. [Kiến trúc](report/architecture/architecture.md)
- **ERD:** thuốc và hoạt chất liên kết nhiều-nhiều qua `medicine_ingredients`; tương tác dựa trên hoạt chất; lịch sử/hồ sơ phân tách theo `owner_id`. [Schema v1.1](report/architecture/Database_v1_1.md) · [ORM](src/backend/database/models.py) · [Migration](src/backend/database/migrations.py)
- **ADR:** ba quyết định về Groq cloud, chuẩn hóa quan hệ thuốc–hoạt chất và token phiên. [ADR](report/architecture/ADR.md)
- **API:** REST/JSON; lỗi FastAPI thường trả `detail`, chưa có mã lỗi nghiệp vụ thống nhất toàn bộ endpoint. [OpenAPI](report/architecture/openapi.json) · [Hướng dẫn API](report/architecture/OpenAPI_Guide.md) · [Hợp đồng lỗi](report/SECURITY_API_SUPPLEMENT.md)

### 3.2. Dữ liệu tham chiếu

Số liệu danh mục ghi nhận ở giai đoạn triển khai:

| Nội dung | Số bản ghi |
|---|---:|
| Thuốc | 19.890 |
| Hoạt chất | 1.265 |
| Thuốc có liên kết hoạt chất | 14.704 |
| Liên kết thuốc–hoạt chất | 28.628 |
| Liên kết đã xác minh trong CSDL | 27.295 |
| Liên kết chờ xác minh | 1.333 |
| Tương tác thuốc | 532 |
| Ghi chú tương tác hoạt chất | 710 |

Nguồn tham chiếu:
- Bộ Y tế, [Quyết định 5948/QĐ-BYT ngày 30/12/2021](https://storage-vnportal.vnpt.vn/bte-khdn/4336/vanban/quyet-dinh-5948-qd-byt.pdf).
- [Hội Dược sĩ Bệnh viện Việt Nam](https://www.duocsivietnamvahp.com/).
- [Nhà thuốc FPT Long Châu](https://nhathuoclongchau.com.vn/) và [Thuốc Biệt Dược](https://thuocbietduoc.com.vn/).

Thông tin chi tiết: [Database](report/architecture/database.md). Trạng thái xác minh liên kết trong CSDL không phải kiểm định lâm sàng độc lập.

### 3.3. Bảo mật và AI

- Token phiên `X-Client-Token` được backend băm SHA-256 thành `owner_id`; kiểm soát truy cập lịch sử/hồ sơ ở phía máy chủ. IP không phải cơ chế xác thực.
- Khóa Groq đặt tại biến môi trường backend, CORS giới hạn origin cấu hình. Không lưu hoặc thử nghiệm bằng hồ sơ bệnh nhân thật.
- Groq Vision xử lý ảnh đầu vào; giới hạn trả OCR thô bằng `OCR_INCLUDE_RAW_TEXT=0` không đồng nghĩa với tự động ẩn danh ảnh.
- AI dùng cho OCR, chuẩn hóa và gợi ý nhóm chỉ định; rà soát tương tác dùng dữ liệu/quy tắc. Các lỗi AI đã ghi nhận gồm OCR sai/sót/trùng dòng, đọc sai định dạng ngày và lỗi mã frontend do AI hỗ trợ.

| Thao tác | Phiên hiện tại | Phiên khác truy cập ID của phiên hiện tại |
|---|---|---|
| Tra cứu danh mục và rà soát | Có | Có thể dùng chức năng chung với token riêng |
| Xem/xóa lịch sử | Có | Không được đọc/xóa bản ghi của phiên hiện tại |
| Tạo/xem/sửa/xóa hồ sơ và gán đơn | Có | Không được thao tác hồ sơ/đơn của phiên hiện tại |
| Quản trị toàn bộ dữ liệu | Không có chức năng | Không có chức năng |

Chi tiết kiểm soát truy cập, OWASP, hợp đồng lỗi và kiểm thử: [Security & AI Evaluation](report/Security_AI_Evaluation.md) · [Bổ sung bảo mật/API](report/SECURITY_API_SUPPLEMENT.md) · [AI_USAGE](AI_USAGE.md). Chưa có audit bảo mật toàn diện.

## 4. Cài đặt và sử dụng

### 4.1. Điều kiện tiên quyết

- Python 3.12, pip, Git.
- Node.js 22 (khuyến nghị), npm.
- Danh mục thuốc `catalog.db.gz`.
- Internet và khóa Groq nếu dùng OCR/AI. Không cần Groq để thử chức năng tra cứu hoặc nhập thủ công và rà soát theo luật.

Các lệnh dưới đây dùng Windows PowerShell.

### 4.2. Lấy mã nguồn

```powershell
git clone -b submit/tra_cuu_thuoc-173820_n06 --single-branch https://github.com/kanzz236/ktpmud-project.git
cd ktpmud-project/submissions/tra_cuu_thuoc_173820_n06
```

### 4.3. Cài backend và cấu hình

```powershell
cd src/backend
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-deploy.txt -r requirements-test.txt
```

Tạo file `.env` trong `src/backend/`:

```dotenv
CLOUD_DEPLOY=1
LLM_MODE=groq
LLM_EXPLAIN=0
GROQ_API_KEY=YOUR_GROQ_API_KEY
GROQ_VISION_MODEL=qwen/qwen3.8-27b
GROQ_TIMEOUT=90
GROQ_MAX_COMPLETION_TOKENS=4096
REQUIRE_EXISTING_DB=1
OCR_INCLUDE_RAW_TEXT=0
CORS_ORIGINS=http://localhost:5173,http://localhost:5174,http://127.0.0.1:5173
```

Lấy khóa riêng từ [Groq Console](https://console.groq.com/keys); model phụ thuộc quyền truy cập của tài khoản. Chỉ dùng `.env` tại máy cá nhân, không commit. Nếu không sử dụng AI, để trống khóa.

### 4.4. Chuẩn bị cơ sở dữ liệu

Tải **[catalog.db.gz (khoảng 25,4 MiB)](https://drive.google.com/file/d/1gCsG5EnoVkzjZTN2uChXIFo03jwb037i/view?usp=sharing)** và đặt trong `src/backend/`. File dữ liệu lớn được lưu ngoài repo. Nguồn dự phòng là `backend/catalog.db.gz` trong [repo triển khai](https://github.com/kanzz236/thamthuoc-deploy) (nếu có quyền truy cập).

Tại `src/backend/`:

```powershell
python prepare_database.py
Test-Path .\sql_app.db
```

Script giữ nguyên `sql_app.db` nếu đã tồn tại; sao lưu trước khi thay cơ sở dữ liệu.

### 4.5. Cài frontend

Mở PowerShell tại thư mục nhóm:

```powershell
cd src/frontend
npm ci
```

Tạo file `.env.local` trong `src/frontend/`:

```dotenv
VITE_API_BASE_URL=http://127.0.0.1:8000
```

### 4.6. Chạy ứng dụng

Sau khi hoàn thành cài đặt và khôi phục dữ liệu, chạy **một lệnh** tại thư mục nhóm:

```powershell
python scripts/run_local.py
```

Frontend: http://127.0.0.1:5173 · Backend: http://127.0.0.1:8000 · Swagger: http://127.0.0.1:8000/docs

Có thể chạy từng thành phần bằng hai terminal:
- Backend tại `src/backend/`, sau khi kích hoạt venv: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`.
- Frontend tại `src/frontend/`: `npm run dev`.

Kiểm tra backend:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

API nghiệp vụ nhận header `X-Client-Token` gồm 64 ký tự hex chữ thường. Frontend tự tạo token; xem [OpenAPI Guide](report/architecture/OpenAPI_Guide.md) khi gọi API trực tiếp.

### 4.7. Kiểm thử

**Một lệnh kiểm thử backend** từ thư mục nhóm:

```powershell
Push-Location src/backend; try { & ./.venv/Scripts/python.exe -m pytest tests -q } finally { Pop-Location }
```

Thu thập coverage, JUnit và log tại `src/backend/` trong venv:

```powershell
python -m pytest tests -v --tb=short --cov=. --cov-config=.coveragerc --cov-report=term-missing --cov-report=html --cov-report=xml --junitxml=pytest_junit.xml 2>&1 | Tee-Object -FilePath pytest_result.txt
```

Bộ test dùng DB tạm, dữ liệu tổng hợp và mock dịch vụ ngoài. Xem báo cáo HTML tại `htmlcov/index.html`.

Frontend: tại `src/frontend/`, chạy:

```powershell
npm run build
```

Kiểm thử UI theo [15 test case frontend](report/evidence/frontend/TEST_REPORT_FRONTEND.md).

**Script kiểm chứng tổng hợp**, tại thư mục nhóm:

```powershell
python scripts/verify_final.py --output "$HOME\Downloads\ThamThuoc_Verify_$(Get-Date -Format yyyyMMdd_HHmmss)" --build --health online
```

Script ghi SHA, pytest, JUnit, coverage và có tùy chọn frontend build/10 lần GET health. Hai lần chạy backend và build ngày 29/12 có minh chứng riêng; chưa có log end-to-end đầy đủ của script hoặc số đo health mới.

### 4.8. Hướng dẫn sử dụng nhanh

1. Tra tên thuốc, mở chi tiết và xem thuốc cùng hoạt chất.
2. Tải/chụp ảnh bao bì, chọn sản phẩm đối chiếu nếu có ứng viên.
3. Tải ảnh đơn giả lập, kiểm tra danh sách thuốc và kết quả rà soát.
4. Sửa/xóa/xác nhận thuốc, lưu và phân tích lại; có thể nhập đơn bằng tay.
5. Xem riêng lịch sử tra cứu, đơn thuốc, bao bì; tạo hồ sơ và chọn nhiều đơn để rà soát liên đơn.

### 4.9. Triển khai

| Thành phần | Cấu hình |
|---|---|
| Frontend | Vercel; root `frontend`; build `npm run build`; output `dist` |
| Backend | Render; root `backend`; build `pip install -r requirements-deploy.txt` |
| Start backend | `python prepare_database.py && uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Health check | `/health` |
| Frontend API URL | `VITE_API_BASE_URL=https://thamthuoc-deploy.onrender.com` |

Các root trên thuộc [repo triển khai](https://github.com/kanzz236/thamthuoc-deploy). Với repo môn học, root tương ứng là `src/frontend` và `src/backend` trong thư mục submission. Cấu hình CORS phù hợp origin Vercel, cấp biến môi trường backend và danh mục thuốc.

## 5. Cấu trúc thư mục

```text
submissions/tra_cuu_thuoc_173820_n06/
├── README.md
├── submission.json
├── AI_USAGE.md
├── CONTRIBUTIONS.md
├── PHAN_BIEN.md
├── scripts/                       # run_local, verify_final
├── report/
│   ├── ThamThuoc_Bao_cao_Final_GitHub.docx
│   ├── RTM.md
│   ├── Test_Report_Final.md
│   ├── KET_QUA_KIEM_THU_29_12_2026.md
│   ├── Survey_Report.md
│   ├── Security_AI_Evaluation.md
│   ├── SECURITY_API_SUPPLEMENT.md
│   ├── BO_SUNG_CHUAN_2026-12-29.md
│   ├── architecture/             # SRS, BDD, ERD, ADR, sơ đồ, OpenAPI
│   └── evidence/                 # backend, frontend, OCR, security, survey,
│                                 # database, review_n28, ci, final_20261229
├── slides/
└── src/
    ├── backend/
    │   ├── main.py
    │   ├── api/
    │   ├── database/
    │   ├── schemas/
    │   ├── services/
    │   ├── utils/
    │   ├── tests/
    │   └── prepare_database.py
    └── frontend/
        ├── src/                  # React, components, API client, CSS
        ├── package.json
        └── vite.config.ts
```

## 6. Nhóm & tuân thủ

| Mã thành viên | Đóng góp |
|---|---|
| `173820_n06_tv01` | Frontend, giao diện, slide bảo vệ |
| `173820_n06_tv02` | Backend, dữ liệu, OCR, phân tích và một phần frontend |
| Cả nhóm | Phân tích yêu cầu, tích hợp, kiểm thử và báo cáo |

[Bảng phân công và đóng góp](CONTRIBUTIONS.md).

Nhóm tuân thủ nguyên tắc Zero PII/PHI: hồ sơ công khai chỉ dùng mã thành viên và dữ liệu tổng hợp hoặc ẩn danh; không commit `.env`, API key, mật khẩu hay dữ liệu cá nhân. Thông tin cá nhân chỉ nằm trong hồ sơ riêng nộp MS Teams và Google Drive.

## 7. Hướng phát triển Tuần 11–15

| Thời điểm | Công việc |
|---|---|
| Tuần 11–15 (học kỳ) | Xác định phạm vi, tích hợp hệ thống, triển khai demo, kiểm thử và hoàn thiện tài liệu |
| 15/11/2026 | Lần pytest đầu gặp lỗi thu thập |
| 08–09/12/2026 | Cập nhật báo cáo, slide và trang tổng hợp sản phẩm |
| 16/12/2026 | Kiểm thử backend/frontend, OCR, khảo sát 24 người và bổ sung tài liệu |
| 22/12/2026 | Review chéo N28 (demo và đọc mã nguồn, chưa chạy độc lập) và trả lời 3 câu phản biện |
| 23–25/12/2026 | Chuẩn hóa slide, report, HDSD, poster và báo cáo đánh giá cuối kỳ |
| 29/12/2026 | Gom 31 sơ đồ Draw.io, đồng bộ mã nguồn, cập nhật tài liệu, chạy 148 test và frontend build |

Hướng phát triển: cải thiện OCR và khả năng phát hiện dữ liệu thiếu, retest FE12, tối ưu tốc độ/dark mode, xác thực tài khoản và lưu trữ bền vững, mở rộng kiểm thử và rà soát bảo mật.

## 8. Tài liệu và minh chứng

| Hạng mục | Tài liệu |
|---|---|
| Báo cáo đồ án (bản công khai) | [Word](report/ThamThuoc_Bao_cao_Final_GitHub.docx) |
| Yêu cầu và truy vết | [SRS](report/architecture/SRS%20v1.0.md) · [RTM](report/RTM.md) · [BDD](report/architecture/BDD_Scenarios.md) |
| Kiến trúc và thiết kế | [Draw.io](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) · [Architecture](report/architecture/) · [ADR](report/architecture/ADR.md) · [ERD](report/architecture/Database_v1_1.md) |
| API | [OpenAPI](report/architecture/openapi.json) · [OpenAPI Guide](report/architecture/OpenAPI_Guide.md) |
| Quản lý dự án | [Charter & Backlog](report/Project_Charter_Backlog.md) |
| Kiểm thử | [Báo cáo 16/12](report/Test_Report_Final.md) · [Kết quả 29/12](report/KET_QUA_KIEM_THU_29_12_2026.md) · [Log và XML](report/evidence/final_20261229/) |
| Bảo mật và AI | [Security & AI Evaluation](report/Security_AI_Evaluation.md) · [AI_USAGE](AI_USAGE.md) |
| Khảo sát | [Survey Report](report/Survey_Report.md) |
| Review chéo N28 | [Review](report/ReviewCheo_N28.md) · [Minh chứng đọc mã nguồn](report/evidence/review_n28/SOURCE_REVIEW.md) |
| Phản biện | [PHAN_BIEN](PHAN_BIEN.md) |
| Slide | [slides/](slides/) |
| Bộ chuẩn 29/12/2026 | [Tài liệu bổ sung](report/BO_SUNG_CHUAN_2026-12-29.md) · [Tiêu chí chấp nhận](report/architecture/Acceptance_Criteria_v1_1.md) · [Bảo mật/API](report/SECURITY_API_SUPPLEMENT.md) · [Mẫu CI](report/evidence/ci/ci-thamthuoc.example.yml) |
