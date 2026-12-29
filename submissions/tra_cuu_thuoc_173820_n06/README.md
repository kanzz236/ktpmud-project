# ThamThuoc v1.1 — Hệ thống hỗ trợ tra cứu thuốc và phân tích đơn thuốc

> **CS-10 · Nhóm N06 · Lớp 173820 · Cập nhật tài liệu 29/12/2026.** ThamThuoc là ứng dụng web hỗ trợ tra cứu thuốc, đọc đơn thuốc và rà soát tương tác dựa trên cơ sở dữ liệu tham chiếu. Sản phẩm có thể dùng để tra cứu và phân tích thông tin thuốc mang tính tham khảo, không thay thế tư vấn của bác sĩ hoặc dược sĩ.

**Đợt bổ sung hồ sơ:** chuẩn Đạt / Xuất sắc công bố ngày 29/12/2026, hạn 23:59 ngày 05/01/2027. [Bộ chuẩn của giảng viên](https://docs.google.com/document/d/105HXEsDxMBaZkorhtCZjdAz7XkRe3uoib29IGF-sVe8/edit?usp=drivesdk).

- [Demo](https://thamthuoc.vercel.app/) · [Trang tổng hợp sản phẩm](https://thamthuoc.my.canva.site/) · [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60)
- [Bộ 31 sơ đồ Draw.io](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) · [Cài đặt và chạy](#4-cài-đặt--cách-sử-dụng) · [Kiểm thử](#48-chạy-kiểm-thử-backend-và-frontend) · [Minh chứng mức Xuất sắc](#7-đối-chiếu-chuẩn-đạt--xuất-sắc)

## 1. Giới thiệu sản phẩm

**Bài toán / người dùng đích:** Người dùng phổ thông có thể gặp khó khăn khi đọc tên thuốc, hàm lượng và hướng dẫn trên đơn thuốc, tìm thông tin của sản phẩm hoặc đối chiếu nhiều loại thuốc. ThamThuoc hướng đến người dân, người bệnh, người chăm sóc, sinh viên và người có nhu cầu tham khảo dữ liệu thuốc.

**Tính năng chính của MVP:**

1. Tra cứu thuốc theo tên, gợi ý từ khóa, xem chi tiết và sản phẩm cùng hoạt chất.
2. Nhận diện thuốc từ ảnh bao bì, vỉ, chai hoặc nhãn thuốc và đối chiếu danh mục.
3. Đọc đơn thuốc từ ảnh, nhập thủ công, chỉnh sửa/xác nhận thông tin và phân tích lại.
4. Rà soát tương tác và trùng hoạt chất dựa trên dữ liệu tham chiếu; thông báo khi thiếu thông tin.
5. Quản lý hồ sơ, lịch sử tra cứu/đơn thuốc/bao bì theo phiên trình duyệt; rà soát tương tác liên đơn.

Phiên bản v1.1 cải tiến giao diện sáng/tối, bố cục hiển thị kết quả, thao tác chỉnh sửa và chọn sản phẩm, phân loại lịch sử, trình bày cảnh báo và bổ sung gợi ý nhóm chỉ định thuốc bằng AI (không chẩn đoán bệnh).

### Sản phẩm và tài liệu trình diễn

| Nội dung | Liên kết |
|---|---|
| Trang tổng hợp sản phẩm | [Canva site](https://thamthuoc.my.canva.site/) |
| Bộ sơ đồ kiến trúc và nghiệp vụ | [173820_N06_so_do_ThamThuoc.drawio — 31 tab](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) |
| Website demo | [ThamThuoc](https://thamthuoc.vercel.app/) |
| Backend API | [Render](https://thamthuoc-deploy.onrender.com/) |
| Swagger UI | [API Docs](https://thamthuoc-deploy.onrender.com/docs) |
| OpenAPI JSON trực tuyến | [openapi.json](https://thamthuoc-deploy.onrender.com/openapi.json) |
| Health check | [GET /health](https://thamthuoc-deploy.onrender.com/health) |
| Video demo | [Desktop](https://drive.google.com/file/d/1d3SoJ5G4BDEb3Iatj8pakIBBVAFskzay/view?usp=sharing) · [Mobile](https://drive.google.com/file/d/1rBR1glyW_p8lCGiQtu-D66c3U5J4shd9/view?usp=sharing) |
| Hướng dẫn sử dụng | [HDSD](https://www.canva.com/design/DAHdKpqm4bY/AXYogWp8ATDlWhix_N_VyA/edit) |
| Khảo sát người dùng | [Google Forms](https://forms.gle/hTaw1T8yVAW5DXkh7) · [Báo cáo](report/Survey_Report.md) |
| Pull Request bài nộp | [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60) |
| Phản biện cuối kỳ | [PHAN_BIEN.md](PHAN_BIEN.md) · [Review chéo N28](report/ReviewCheo_N28.md) |
| Mã nguồn triển khai riêng | [thamthuoc-deploy](https://github.com/kanzz236/thamthuoc-deploy) (có thể cần quyền truy cập) |

### Tài khoản demo và quyền sử dụng

Ứng dụng không có luồng đăng nhập hoặc vai trò quản trị riêng. Hồ sơ chỉ là nhóm đơn thuốc, không phải tài khoản xác thực.

| Vai trò thực tế | Tên đăng nhập | Mật khẩu | Dữ liệu mẫu / cách truy cập |
|---|---|---|---|
| Người dùng thông thường | Không áp dụng | Không áp dụng | Vào website trực tiếp; tìm tên thuốc có trong danh mục, ví dụ `Paracetamol`; tạo hồ sơ `Demo 01`, nhập đơn mẫu. |
| Quản trị viên | Không có trong phạm vi MVP | Không áp dụng | Không có màn hình quản trị hoặc tài khoản quản trị demo. |

Token phiên được tạo tự động ở frontend, không cần cấp credential cho giảng viên. Danh mục thuốc có sẵn khi khôi phục file dữ liệu; các hồ sơ demo do người dùng tạo, không seed thông tin bệnh nhân. Chỉ thử bằng dữ liệu giả, không tải ảnh đơn thật. Các ca backend sử dụng seed giả lập độc lập, không phải dữ liệu y khoa.

> Link demo, video, HDSD, Draw.io và dữ liệu được ghi theo liên kết nhóm cung cấp; cần mở thử trong cửa sổ ẩn danh và xác nhận quyền xem/tải trước khi nộp. Không coi việc liệt kê link là minh chứng đã truy cập thành công.

## 2. Phạm vi MVP

**Bảng Đã làm / Chưa làm:**

| Trạng thái | Nội dung |
|---|---|
| ✅ Đã làm | Tra cứu thuốc; gợi ý; chi tiết và cùng hoạt chất; nhận diện ảnh bao bì/đơn thuốc; nhập đơn thủ công; chọn sản phẩm; chỉnh sửa và phân tích lại; rà soát tương tác/trùng hoạt chất; quản lý hồ sơ, lịch sử và liên đơn. |
| ✅ Đã làm | Tích hợp React–FastAPI–SQLite, dịch vụ OCR Groq Vision, giao diện sáng/tối, thông báo tiến trình và lỗi; triển khai web trên Vercel và Render. |
| ✅ Đã làm | Bộ kiểm thử backend, đánh giá OCR bước đầu, kiểm thử frontend thủ công, khảo sát 24 phản hồi, báo cáo cuối kỳ, SRS/RTM, OpenAPI, khai báo AI và bảng phân công. Đã bổ sung review chéo N28 (xem demo và đọc mã nguồn; chưa chạy độc lập) và phản biện cuối kỳ ngày 22/12; bộ 31 sơ đồ và report cập nhật 29/12. |
| 🚧 Đang hoàn thiện | Khắc phục lỗi FE12 (kết quả kiểm tra nhanh cũ khi xóa thuốc), cải thiện OCR/tốc độ và khả năng đọc chế độ tối; rà slide/video, đồng bộ report PDF, checklist, quyền xem link và đối chiếu phiên bản chấm. |
| ⬜ Chưa làm | Đăng nhập tài khoản và phân quyền hoàn chỉnh; lưu trữ bền vững trên cloud; kiểm thử tải, kiểm thử responsive đầy đủ, CI chạy toàn bộ bộ test tự động mỗi push/PR (chưa có minh chứng), đánh giá bảo mật chuyên sâu và đánh giá lâm sàng. |
| 🚫 Ngoài phạm vi | Tra cứu thuốc theo triệu chứng, chẩn đoán bệnh, kê đơn tự động, lựa chọn phác đồ điều trị, tự động thay thế thuốc hoặc thay thế tư vấn của bác sĩ/dược sĩ. |

### 2.1. Kết quả kiểm thử ngày 16/12/2026

| Hạng mục | Kết quả | Minh chứng |
|---|---|---|
| Backend — pytest (lần chạy nền) | **99/99 lượt đạt** sau sửa lỗi parser ngày kê (trước sửa 97/99); log sau sửa 4,72 giây. | [Log sau sửa](report/evidence/backend/pytest_after.txt) · [JUnit XML](report/evidence/backend/junit_after.xml) |
| Line coverage backend | **60,8%** (3067/5044 câu lệnh); API 87,4%, services 55,5%. | [Coverage XML](report/evidence/backend/coverage_after.xml) |
| Backend — kiểm thử bảo mật bổ sung | **103/103 lượt đạt trên bản sao đã vá** (99 cũ + 4 mới), 1,69 giây; trước vá 2/4 ca bảo mật đạt; chưa xác minh tích hợp, chưa đo lại coverage. | [Security & AI Evaluation](report/Security_AI_Evaluation.md) · [Log](report/evidence/security/security_after_pytest.txt) |
| Frontend — thủ công | **14/15 ca đạt (93,3%)**; FE12 chưa đạt. | [Báo cáo frontend](report/evidence/frontend/TEST_REPORT_FRONTEND.md) · [Ảnh lỗi](report/evidence/frontend/screenshots/ThamThuoc_FE_stale_result.jpg) |
| OCR — 4 ảnh khác nhau | Đúng 9/13 tên thuốc: Recall **69,2%**, Precision **81,8%**, F1 **75,0%**. | [Đánh giá OCR](report/evidence/ocr/OCR_Evaluation.md) · [CSV](report/evidence/ocr/ocr_cases.csv) |
| Truy vết yêu cầu | 35 yêu cầu chức năng, 26 phi chức năng, 8 nghiệp vụ và 13 người dùng được lập ma trận. | [RTM](report/RTM.md) |

Kết quả ngày 16/12: backend dùng SQLite tạm và mô phỏng HTTP Groq (pytest/pytest-cov; log nền 99 lượt với 3 warnings, Linux / Python 3.12.16); frontend gồm 15 ca kiểm tra trực tiếp trên Chrome desktop; OCR dùng 4 ảnh khác nhau, đối chiếu tên thuốc trước chỉnh sửa (13 dòng mong đợi, 11 dòng trả về, 9 tên đúng). Recall = 9/13, precision = 9/11, F1 = trung bình điều hòa của recall và precision. Không tính ảnh trùng hai lần.

Chiến lược: unit test cho parser/quy tắc/migration; integration test cho API, DB, cách ly phiên và provider giả lập; smoke test UI thủ công cho luồng chính; đánh giá OCR bằng ảnh mẫu. Chưa có bộ E2E tự động đầy đủ. Line coverage đếm câu lệnh thực thi, không phải branch coverage hoặc độ chính xác. Các nhánh OCR local, parser dòng và phân tích đơn cần test thêm; phạm vi đo ghi trong `.coveragerc`. Coverage không phải độ chính xác OCR, tỷ lệ test đạt không chứng minh dữ liệu y khoa chính xác. Kết quả chỉ áp dụng cho phiên bản và phạm vi đã kiểm thử; chưa xác minh SHA bản triển khai trùng commit nộp cuối.

Xem [Test Report Final](report/Test_Report_Final.md) và [minh chứng kiểm thử](report/evidence/).

### 2.2. Khảo sát người dùng

Khảo sát trực tuyến qua Google Forms về trải nghiệm DrugApp/ThamThuoc, tổng hợp ngày 16/12/2026: **N = 24** phản hồi, 8 tiêu chí theo thang Likert 1–5 và 6 góp ý tự do. Điểm TB = tổng điểm có trọng số / 24; hài lòng = số phản hồi mức 4–5 / 24. Không có dữ liệu từng phiếu hay thông tin phân nhóm/cách chọn mẫu để đánh giá tính đại diện.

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

22/24 người (91,7%) chọn hài lòng hoặc rất hài lòng về trải nghiệm tổng thể. Người dùng đánh giá tốt giao diện và nhận diện bao bì; góp ý chính là tốc độ phân tích đơn, khả năng đọc chữ trong dark mode và nguồn xác thực thông tin. Thống kê phản ánh cảm nhận người dùng, không phải độ chính xác lâm sàng. Hướng cải thiện dựa vào khảo sát: ưu tiên tương phản chữ ở dark mode, phân tích thời gian xử lý OCR/cache và trình bày nguồn; chưa có minh chứng retest sau thay đổi do khảo sát, vì vậy không tự nhận đã cải thiện định lượng.

- [Báo cáo khảo sát](report/Survey_Report.md)
- [Biểu đồ gốc](report/evidence/survey/survey_chart.webp)
- [Dữ liệu tổng hợp CSV](report/evidence/survey/survey_summary.csv) · [Góp ý ẩn danh](report/evidence/survey/survey_feedback.csv)

### 2.3. Bảng truy vết rút gọn và tiêu chí chấp nhận

Bảng dưới đây dùng mã FR/UC trong SRS và báo cáo, ưu tiên Must cho các luồng cốt lõi trong phạm vi MVP (phân loại rút gọn để nghiệm thu), không thay thế [RTM đầy đủ](report/RTM.md). Trạng thái dựa trên phạm vi test thật, không mặc định tất cả luồng đã hoàn thiện.

| Yêu cầu / ưu tiên | Tiêu chí chấp nhận | Màn hình / API chính | Kiểm thử / minh chứng | Trạng thái thật |
|---|---|---|---|---|
| UC-01 · FR-01–02, 33 · Must | Tìm theo tên, gợi ý, trả danh sách hoặc không có kết quả | Tra cứu · GET /medicines; GET /api/v1/drugs/suggest | BE04–06, BE09; FE03, FE05, FE10 | Đã xong trong test |
| UC-02/04 · FR-03–04 · Must | Xem đúng sản phẩm và tập thuốc cùng hoạt chất | Chi tiết · GET /medicines/{id}; /detail-with-alternatives | BE07–08; FE04 | API đạt; UI cùng hoạt chất chưa thử riêng |
| UC-03 · FR-05–07 · Must | Nhận diện bao bì và đối chiếu ứng viên | Tra cứu ảnh · POST /api/v1/medicines/identify-by-image | BE32–34; UT06, UT16; FE08 | Một phần: chưa đánh giá tập ảnh bao bì thật |
| UC-05 · FR-08–13 · Must | Trích xuất thuốc; đánh dấu trường thiếu/sai cần xác nhận | Phân tích đơn · POST /api/v1/ocr/scan | BE30–34; RX01–04 | Một phần: 9/13 tên đúng trên tập mẫu |
| UC-06 · FR-14–15, 26 · Must | Nhập/sửa/xóa, lưu và cập nhật kết quả theo danh sách mới | POST /api/v1/prescriptions/manual; PUT /api/v1/history/{id}/medicines; POST /api/v1/history/{id}/reanalyze | BE22–24, BE29; FE09, FE12 | Một phần: FE12 chưa retest |
| UC-07 · FR-16–20, 35 · Must | Rà soát theo hoạt chất đã xác minh, báo trùng/thiếu dữ liệu | POST /api/v1/interactions/analyze | BE12–19; UT10, UT14; FE11 | Đạt trong phạm vi dữ liệu giả lập; không kiểm định lâm sàng |
| UC-08 · FR-21, 27–31 · Must | Tạo hồ sơ, gán đơn, chọn đơn để rà soát liên đơn | /api/v1/profiles; POST /api/v1/interactions/check-multiple-prescriptions | BE20–29; FE07, FE13–14 | Một phần: chưa thử E2E liên đơn hợp lệ |
| UC-09 · FR-22–26 · Must | Lưu/xem/xóa lịch sử đúng phiên | /medicines/history/list; /api/v1/history | BE10, BE22, BE29–30; FE06–07 | API đạt; UI xóa chưa thử đủ |
| FR-32–34; NFR-18–22, 26 · Must | Kiểm tra đầu vào/token, báo lỗi, health check | API validation; GET /health | BE01–03, BE11, BE33–37; SEC01–02 | Một phần: bản vá bảo mật chờ xác minh tích hợp |

Xem [SRS](report/architecture/SRS%20v1.0.md), [User Story](report/architecture/user_stories.md), [BDD](report/architecture/BDD_Scenarios.md), [RTM đầy đủ](report/RTM.md), [test case CSV](report/evidence/backend/test_cases.csv) và [báo cáo frontend](report/evidence/frontend/TEST_REPORT_FRONTEND.md). Bảng được rút gọn để chấm, không khẳng định tiêu chí đã được kiểm thử trên SHA cuối.

### 2.4. Lỗi đã biết và cách tránh tạm thời

| Lỗi / giới hạn | Ảnh hưởng | Cách tránh tạm thời / minh chứng |
|---|---|---|
| OCR đọc sai, bỏ sót hoặc lặp dòng thuốc | Có thể phân tích thiếu thuốc hoặc nhầm hoạt chất | Dùng ảnh mẫu rõ, đối chiếu ảnh gốc; sửa/chọn sản phẩm rồi phân tích lại. [RX01–04](report/evidence/ocr/OCR_Evaluation.md). |
| FE12 giữ kết quả kiểm tra nhanh cũ khi đổi/xóa thuốc | Có thể hiểu nhầm kết quả của danh sách trước | Không dùng kết quả cũ; chạy kiểm tra lại. [Bản vá và hướng dẫn retest](report/evidence/frontend/FE12_Retest.md); chưa có log retest. |
| Tệp giả ảnh từng gây lỗi 500 và lưu bản ghi lỗi | Đầu vào bất thường có thể gây lỗi | Chỉ tải ảnh hợp lệ; bản sao dùng Pillow kiểm tra nội dung đã đạt 4/4 ca bảo mật. [Minh chứng](report/Security_AI_Evaluation.md); chưa xác minh trên triển khai cuối. |
| Cold start Render, timeout/quota Groq, tốc độ OCR | Chờ lâu hoặc không phân tích được | Kiểm tra /health, chờ dịch vụ; dùng nhập tay khi OCR không khả dụng. Chưa có đo p95 hoặc load test. |
| Giao diện tối còn chữ khó đọc theo phản hồi | Giảm khả năng tiếp cận | Đổi sang sáng nếu cần; ưu tiên rà tương phản và kiểm thử lại. [Khảo sát](report/Survey_Report.md). |
| Lịch sử theo token trình duyệt, SQLite trên gói miễn phí | Không đồng bộ thiết bị; có thể mất lịch sử qua restart/redeploy | Chỉ dùng dữ liệu giả; không dùng làm hồ sơ sức khỏe thật, không chia sẻ token. |
| Danh mục tương tác chưa đầy đủ | Cặp không có bản ghi không đồng nghĩa an toàn | Đối chiếu nguồn, xác minh hoạt chất, hỏi bác sĩ/dược sĩ; không tự thay đổi thuốc. |

## 3. Kiến trúc & công nghệ

**Bộ sơ đồ Draw.io thống nhất:** [Mở file 31 tab được đánh số 1–31](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing). Gồm sơ đồ hệ thống, phân rã chức năng, Use Case tổng thể và chi tiết, ERD, C4 mức 1–3, DFD mức 0–1, Class, Deployment, Sequence và các quy trình nghiệp vụ/OCR. Các sơ đồ tổng hợp đồng bộ với report Word cập nhật 29/12; ERD bám mô hình ORM/migration và tài liệu schema danh mục. Chưa kiểm tra trực tiếp schema catalog sản xuất tại SHA chấm. Nếu Drive không hiển thị trực tiếp, tải file .drawio và mở bằng [diagrams.net](https://app.diagrams.net/) → File → Open From → Device; đặt quyền **ai có đường liên kết đều xem được** và thử ẩn danh trước nộp.

```mermaid
flowchart TD
    U[Người dùng] --> FE["React / TypeScript · Vercel"]
    FE <-->|HTTPS REST JSON| BE["FastAPI · Render"]
    BE <-->|Ảnh đơn / bao bì| OCR["Groq Vision API"]
    OCR --> P["Parser và chuẩn hóa"]
    BE --> P
    P --> M["Đối chiếu sản phẩm / hoạt chất"]
    DB[("SQLite · danh mục, tương tác, lịch sử, hồ sơ")] <--> M
    M --> I["Rà soát tương tác theo luật và CSDL"]
    DB <--> I
    M --> H["Gợi ý nhóm chỉ định (tùy chọn)"]
    H <-->|Dữ liệu chỉ định đã đối chiếu| OCR
    I --> BE
    H --> BE
    BE <--> DB
```

Backend điều phối OCR, parser, đối chiếu danh mục, xác minh hoạt chất, phân tích tương tác và lưu lịch sử. Các chức năng tra cứu và rà soát tương tác dùng cơ sở dữ liệu/quy tắc; AI không tự xác minh hoạt chất hoặc tạo bản ghi tương tác. Giao diện hiển thị kết quả, mức độ đầy đủ và cảnh báo; người dùng kiểm tra thông tin OCR trước khi sử dụng.

| Thành phần | Công nghệ |
|---|---|
| Frontend | React 18, TypeScript 5.6, Vite 6, Tailwind CSS 3.4, Axios, Lucide React |
| Backend | Python 3.12, FastAPI (API version 2.1.0), Uvicorn, Pydantic |
| Database | SQLite, SQLAlchemy 2.x |
| OCR trực tuyến | Groq Vision API; model mặc định mã nguồn `qwen/qwen3.8-27b` (phụ thuộc cấu hình tài khoản) |
| OCR/AI local (tùy chọn) | PaddleOCR, Ollama, Qwen2.5:3b |
| Xử lý | RapidFuzz, Pillow, Requests, quy tắc/parser |
| Kiểm thử | pytest, pytest-cov, HTTPX/FastAPI TestClient; kiểm tra build TypeScript/Vite; test UI thủ công |
| Triển khai và quản lý phiên bản | Vercel, Render, Git, GitHub |

### Kiến trúc C4, ERD, ADR và hợp đồng lỗi

- **C4 C1:** người dùng truy cập hệ thống; Groq Vision là dịch vụ ngoài. **C2:** React/TypeScript/Vercel, FastAPI/Render, SQLite và dịch vụ OCR. **C3:** các router API, services OCR/parser/matching/tương tác, tầng dữ liệu của backend. [File Draw.io](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing).
- **ERD:** bảng thuốc, hoạt chất và liên kết nhiều-nhiều `medicine_ingredients` có khóa ghép; tương tác tham chiếu theo hoạt chất; lịch sử tra cứu, lịch sử ảnh/đơn và hồ sơ mang `owner_id`. Liên kết `profile_id` được kiểm soát bởi ứng dụng, không khẳng định có FK cứng. [Schema v1.1](report/architecture/Database_v1_1.md), [models](src/backend/database/models.py) và [migration](src/backend/database/migrations.py).
- **3 ADR hồi cứu:** [ADR.md](report/architecture/ADR.md) — Groq cloud thay OCR local chính (đổi chi phí, latency, quota và quyền riêng tư); quan hệ nhiều-nhiều thuốc/hoạt chất (tăng yêu cầu đồng bộ); token phiên thay IP/tài khoản (dễ dùng, chưa xác thực danh tính hoặc đồng bộ đa thiết bị).
- **API:** [OpenAPI sinh từ snapshot FastAPI](report/architecture/openapi.json), [Swagger](https://thamthuoc-deploy.onrender.com/docs), [hướng dẫn](report/architecture/OpenAPI_Guide.md). Chưa xác nhận mọi endpoint online khớp SHA cuối cùng.

| HTTP | Ý nghĩa hiện hành |
|---|---|
| 400 | Đầu vào hoặc định dạng ảnh không hợp lệ |
| 401 | Thiếu/sai token phiên |
| 404 | Không tìm thấy đối tượng trong phạm vi phiên |
| 413 | Ảnh vượt giới hạn |
| 422 | Dữ liệu không đúng schema FastAPI |
| 500 | Lỗi xử lý phía máy chủ |
| 503 | Dịch vụ chưa sẵn sàng, gồm health check khi DB không sẵn sàng |

Lỗi FastAPI thường có trường JSON `detail` (thông báo hoặc danh sách lỗi validation). Chưa có mã lỗi nghiệp vụ thống nhất cho mọi endpoint và chưa rà toàn bộ chi tiết exception để tránh lộ nội bộ. [API backend](src/backend/api/).

### 3.1. Cấu trúc mã nguồn

```text
src/
├── backend/
│   ├── api/                         # REST API
│   ├── database/                    # SQLAlchemy, models, migration
│   ├── schemas/                     # schema dữ liệu
│   ├── services/                    # OCR, parser, matching, tương tác, profile
│   ├── utils/
│   ├── tests/                       # bộ test backend
│   ├── main.py
│   ├── prepare_database.py
│   ├── requirements-deploy.txt
│   ├── requirements-test.txt
│   └── .coveragerc
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   ├── data/
│   │   ├── types/
│   │   ├── App.tsx
│   │   └── index.css
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.ts
│   └── vercel.json
├── .gitignore
└── render.yaml
```

### 3.2. Dữ liệu tham chiếu

Thống kê danh mục đã ghi nhận trong báo cáo và health check giai đoạn triển khai (có thể thay đổi theo bản CSDL):

| Nội dung | Số bản ghi |
|---|---:|
| Thuốc | 19.890 |
| Hoạt chất | 1.265 |
| Thuốc có liên kết hoạt chất | 14.704 |
| Liên kết thuốc – hoạt chất | 28.628 |
| Liên kết đã xác minh trong CSDL | 27.295 |
| Liên kết chờ xác minh | 1.333 |
| Tương tác thuốc | 532 |
| Ghi chú tương tác hoạt chất | 710 |

Nguồn dữ liệu và tham khảo:

- Bộ Y tế (2021), [Quyết định 5948/QĐ-BYT ngày 30/12/2021](https://storage-vnportal.vnpt.vn/bte-khdn/4336/vanban/quyet-dinh-5948-qd-byt.pdf) về Danh mục tương tác thuốc chống chỉ định trong thực hành lâm sàng.
- [Hội Dược sĩ Bệnh viện Việt Nam](https://www.duocsivietnamvahp.com/) — tham khảo tra cứu tương tác thuốc.
- [Nhà thuốc FPT Long Châu](https://nhathuoclongchau.com.vn/) và [Thuốc Biệt Dược](https://thuocbietduoc.com.vn/) — tham khảo thông tin thuốc/sản phẩm.

Các nguồn và dữ liệu được trình bày chi tiết hơn trong báo cáo Word, [database.md](report/architecture/database.md) và [AI_USAGE.md](AI_USAGE.md). Trạng thái đã xác minh trong CSDL là trạng thái liên kết dữ liệu, không đồng nghĩa với đánh giá lâm sàng độc lập.

### 3.3. Bảo mật và phạm vi AI

- Không cần đăng nhập. Frontend tạo token phiên trình duyệt; API nhận `X-Client-Token`, backend dùng SHA-256 làm `owner_id` để phân tách lịch sử/hồ sơ theo phiên.
- Backend có thể ghi nhận địa chỉ IP nhưng IP không phải cơ chế xác thực/chủ sở hữu. Cơ chế phiên không thay thế xác thực tài khoản/phân quyền đầy đủ.
- Khóa Groq chỉ nằm trong biến môi trường backend, không công khai trên frontend. CORS giới hạn origin được cấu hình.
- Groq Vision xử lý ảnh gốc; không tải ảnh chứa thông tin bệnh nhân. Mặc định nội dung OCR thô được hạn chế trả về (`OCR_INCLUDE_RAW_TEXT=0`); đây không phải phương pháp ẩn danh ảnh trước khi gửi.
- Gợi ý nhóm chỉ định sử dụng dữ liệu chỉ định của thuốc đã đối chiếu, không chẩn đoán bệnh. [Khai báo AI](AI_USAGE.md) nêu phạm vi sử dụng AI trong sản phẩm và quá trình phát triển.
- Chưa thực hiện audit bảo mật đầy đủ, quét toàn bộ lịch sử Git hay kiểm thử đồng thời quy mô lớn. Không sử dụng sản phẩm để lưu hồ sơ sức khỏe thật.

**Bảng vai trò × chức năng (phạm vi thực tế)**

| Thao tác | Người dùng — phiên hiện tại | Phiên khác gửi ID của phiên hiện tại | Kiểm tra phía máy chủ |
|---|---|---|---|
| Tra cứu thuốc, xem thông tin danh mục và rà soát tương tác | Có | Có thể tra cứu danh mục chung với token riêng | Token phiên hợp lệ; API dùng CSDL/quy tắc |
| Tạo/xem/xóa lịch sử của mình | Có | Không được đọc/xóa bản ghi người khác | Lọc theo owner_id; BE03, BE10, BE30 |
| Tạo/xem/sửa/xóa hồ sơ của mình và gán đơn | Có | Không được thao tác hồ sơ/đơn người khác | Kiểm tra owner_id; BE20, BE22, BE29–30 |
| Quản trị nội dung và toàn bộ hồ sơ | Không có chức năng | Không có chức năng | Không có role admin trong MVP |

**Rà soát OWASP rút gọn**

| Rủi ro | Biện pháp / minh chứng | Phạm vi chưa kiểm chứng |
|---|---|---|
| Broken access control / IDOR | Token phiên, owner_id; BE03, BE10, BE20, BE22, BE29–30 | Chưa đăng nhập/xác thực danh tính |
| Injection / đầu vào | Truy vấn tham số hóa; BE11; BE33–34; test tệp giả ảnh SEC02a/b | Chưa audit mọi câu truy vấn; bản vá kiểm tra ảnh chưa xác nhận deploy |
| Secret / cấu hình | Biến môi trường backend, CORS; SEC01a/b | Chưa quét toàn bộ lịch sử Git hoặc cấu hình cloud |
| Library và lỗi/log | Kiểm soát output OCR thô, timeout; BE35–37 | Chưa audit thư viện toàn diện, log, retention và backup |

Chi tiết tại [Security_AI_Evaluation.md](report/Security_AI_Evaluation.md). Khi phát hiện secret từng bị lộ trong repo, thu hồi/rotate ngay, rà lại lịch sử và thông báo giảng viên, không gửi giá trị khóa.

**AI — lỗi và cách kiểm chứng đã ghi nhận:** OCR sai/sót/trùng dòng (RX01–04; đối chiếu và yêu cầu xác nhận); parser ngày kê sai với hai định dạng (UT04, sửa và chạy lại 99/99); mã hỗ trợ frontend từng sử dụng icon không có trong lucide-react và biến filter còn sót (chỉnh sau lỗi build TypeScript; chưa khẳng định FE12 đã retest). [AI_USAGE.md](AI_USAGE.md) giải thích công cụ, các thành viên, phạm vi, kiểm chứng, giới hạn và trách nhiệm. Không sử dụng LLM quyết định tương tác.

## 4. Cài đặt & cách sử dụng

### Chạy nhanh (Windows PowerShell)

Các bước cài đặt và cấu hình lần đầu ở mục 4.1–4.7, bao gồm khôi phục CSDL, tạo venv, cài dependencies, tạo `.env`/ `.env.local` và `npm ci`. Sau khi hoàn thành setup, mở PowerShell tại thư mục nhóm; **một lệnh chính** sau mở backend trong tiến trình riêng và chạy frontend trong terminal hiện tại:

```powershell
Start-Process -FilePath (Join-Path (Get-Location) 'src/backend/.venv/Scripts/python.exe') -ArgumentList '-m','uvicorn','main:app','--host','127.0.0.1','--port','8000' -WorkingDirectory (Join-Path (Get-Location) 'src/backend'); npm --prefix ./src/frontend run dev
```

- Web: http://localhost:5173 — API: http://127.0.0.1:8000 — health: http://127.0.0.1:8000/health.
- Đợi API báo sẵn sàng; nếu không được, chạy tách hai terminal ở mục 4.6–4.7 để thấy log. Dừng frontend và backend bằng Ctrl+C ở từng terminal.
- **Một lệnh test backend** (đã cài thêm `requirements-test.txt`, chạy từ thư mục nhóm):

```powershell
Push-Location src/backend; try { & ./.venv/Scripts/python.exe -m pytest tests -q } finally { Pop-Location }
```

Hai lệnh trên ghép các lệnh đã dùng trong quy trình local, không khẳng định đã thử trên máy sạch Windows ở commit cuối. Chạy mới và lưu log để xác nhận khi nộp.

### 4.1. Môi trường

- Python 3.12 (nhóm phát triển trên Windows 10/11; Python 3.12.5 trên máy nhóm, log bổ sung dùng Python 3.12.16 trên Linux), pip, Git.
- Node.js 22 (khuyến nghị), npm.
- File danh mục thuốc `catalog.db.gz` hoặc `sql_app.db`.
- Internet và khóa Groq hợp lệ nếu sử dụng chức năng nhận diện hình ảnh/gợi ý AI. Tra cứu, nhập tay và rà soát theo luật không cần gọi AI trong cấu hình mặc định.
- Hướng dẫn sử dụng chế độ Groq, không bắt buộc cài PaddleOCR/Ollama.

### 4.2. Lấy mã nguồn

Mở PowerShell tại thư mục muốn tải mã nguồn:

```powershell
git clone -b submit/tra_cuu_thuoc-173820_n06 --single-branch https://github.com/kanzz236/ktpmud-project.git
cd ktpmud-project/submissions/tra_cuu_thuoc_173820_n06
```

Nếu đang chấm một commit cụ thể, checkout đúng commit trong bài PDF Teams bằng `git checkout <SHA-được-chấm>` (thay bằng hash thực tế). Nếu đã clone repo, chỉ mở terminal tại thư mục nhóm.

### 4.3. Cài đặt backend

```powershell
cd src/backend
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-deploy.txt
```

### 4.4. Cấu hình backend

Tạo file `.env` trong `src/backend/` (chỉ sử dụng tại máy local, không commit):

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

Thay giá trị tượng trưng bằng khóa của bạn tại [Groq Console](https://console.groq.com/keys); nếu chưa có khóa, để trống và chỉ thử các chức năng không cần AI. Model cần khả dụng trên tài khoản Groq. Chế độ `CLOUD_DEPLOY=1` chọn Groq và tắt diễn giải bằng Ollama, phù hợp gói dependency deploy.

### 4.5. Chuẩn bị cơ sở dữ liệu

`catalog.db.gz` có dung lượng khoảng 25,4 MiB, vượt giới hạn 10 MB của repo môn học nên không commit vào bài nộp.

- **Tải danh mục thuốc:** [catalog.db.gz — Google Drive](https://drive.google.com/file/d/1gCsG5EnoVkzjZTN2uChXIFo03jwb037i/view?usp=sharing) (liên kết do nhóm cung cấp).
- Nguồn dự phòng: kho triển khai [thamthuoc-deploy](https://github.com/kanzz236/thamthuoc-deploy), file `backend/catalog.db.gz`.

Tải file từ Google Drive, giữ tên `catalog.db.gz`, chép vào `src/backend/`; chỉ sử dụng bản danh mục đã được rà soát và không chứa hồ sơ/lịch sử cá nhân.

Nếu tải Drive không thành công và có quyền truy cập repo triển khai, có thể lấy bản danh mục dự phòng bằng PowerShell từ thư mục `src/backend/`:

```powershell
$catalogRepo = Join-Path $env:TEMP ("thamthuoc-catalog-" + [Guid]::NewGuid().ToString("N"))
git clone --depth 1 --branch main https://github.com/kanzz236/thamthuoc-deploy.git $catalogRepo
if ($LASTEXITCODE -ne 0) { throw "Không tải được repo dữ liệu; cần xin quyền truy cập hoặc file danh mục từ nhóm." }
Copy-Item (Join-Path $catalogRepo "backend\catalog.db.gz") .\catalog.db.gz
```

Chỉ dùng bản danh mục đã rà soát, không có lịch sử/hồ sơ thật. Trường hợp không có quyền hoặc file đã được chuyển vị trí, yêu cầu nhóm cung cấp bản dữ liệu được phép chia sẻ. **Trước khi nộp, kiểm tra link Google Drive ở cửa sổ ẩn danh, bảo đảm giảng viên có quyền xem/tải.** Quyền tải chưa được kiểm tra độc lập. Không thay bằng CSDL trống nếu muốn kiểm tra chức năng tra cứu.

Khôi phục và kiểm tra file:

```powershell
python prepare_database.py
Test-Path .\sql_app.db
```

Script giữ nguyên `sql_app.db` đã tồn tại; không ghi đè dữ liệu. Nếu cần thay danh mục, sao lưu file cũ trước khi khôi phục.

### 4.6. Chạy backend

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Tại một terminal khác:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health | ConvertTo-Json -Depth 10
```

Kiểm tra `ready=true`, CSDL sẵn sàng và Groq đã được cấu hình nếu cần quét ảnh.

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

Lưu ý các API nghiệp vụ nhận header `X-Client-Token` gồm 64 ký tự hex chữ thường. Frontend tự tạo token; kiểm tra API thủ công bằng hướng dẫn tại [OpenAPI_Guide.md](report/architecture/OpenAPI_Guide.md). Thiếu token có thể trả 401 mặc dù website không yêu cầu người dùng đăng nhập.

### 4.7. Chạy frontend

Mở terminal PowerShell thứ hai tại thư mục nhóm:

```powershell
cd src/frontend
npm ci
```

Tạo `.env.local` trong `src/frontend/`:

```dotenv
VITE_API_BASE_URL=http://127.0.0.1:8000
```

```powershell
npm run dev
```

Mở http://localhost:5173 hoặc địa chỉ Vite hiển thị trong terminal. Giữ cả terminal backend và frontend đang chạy.

Kiểm tra build production:

```powershell
npm run build
```

### 4.8. Chạy kiểm thử backend và frontend

**Backend:** tại `src/backend/`, trong môi trường ảo đã kích hoạt, bảo đảm có `tests/`, `requirements-test.txt` và `.coveragerc`.

```powershell
python -m pip install -r requirements-deploy.txt -r requirements-test.txt
python -m pytest --collect-only -q
python -m pytest tests -v --tb=short --cov=. --cov-config=.coveragerc --cov-report=term-missing --cov-report=html --cov-report=xml --junitxml=pytest_junit.xml 2>&1 | Tee-Object -FilePath pytest_result.txt
```

Bộ pytest dùng database tạm, dữ liệu tổng hợp và mock phản hồi Groq; không cần khóa API thực hoặc CSDL danh mục production. Coverage dùng line coverage, loại mã test, môi trường ảo/thư viện ngoài, mã *_old.py và prepare_database.py theo `.coveragerc`; kiểm tra cả parser và OCR local với các phần chưa phủ. Mở `htmlcov/index.html` để xem chi tiết. Giữ log/XML kết quả làm minh chứng, không commit file cache/venv hoặc dữ liệu phát sinh.

**Frontend:** chạy `npm run build`, mở web, thực hiện 15 ca tại [TEST_REPORT_FRONTEND.md](report/evidence/frontend/TEST_REPORT_FRONTEND.md). Đây là smoke test thủ công, chưa có suite frontend tự động. Bản sửa FE12 đã chuẩn bị; xem [hướng dẫn retest](report/evidence/frontend/FE12_Retest.md). Chưa xác nhận build/kiểm thử trình duyệt sau vá; kiểm tra lại FE12 trước phát hành.

**OCR:** dùng ảnh tổng hợp/đã ẩn danh trước khi upload; so sánh tên thuốc, hàm lượng và số dòng với nội dung gốc. Xem [OCR_Evaluation.md](report/evidence/ocr/OCR_Evaluation.md).

### 4.9. Hướng dẫn sử dụng nhanh

1. **Tra cứu thuốc:** nhập tên → nhận kết quả ngay dưới ô tìm kiếm → mở chi tiết; có thể xem thuốc cùng hoạt chất. Không tự thay thế thuốc chỉ vì trùng hoạt chất.
2. **Nhận diện ảnh bao bì:** chọn hoặc chụp ảnh → nhận diện → đối chiếu danh mục → xác nhận nếu có ứng viên. Không tự suy đoán tên thuốc chưa đọc rõ.
3. **Phân tích đơn thuốc:** tải ảnh tổng hợp → chờ kết quả → xem kết quả rà soát và danh sách thuốc; kiểm tra hoạt chất, tên/hàm lượng/cách dùng, chọn sản phẩm hoặc sửa/xóa thuốc → lưu và phân tích lại.
4. **Nhập thủ công:** thêm các dòng thuốc, nhập tên và chọn sản phẩm → kiểm tra nhanh hoặc lưu đơn và phân tích; kiểm tra kết quả phù hợp danh sách hiện tại (FE12 đang cần khắc phục).
5. **Lịch sử:** xem riêng lịch sử tra cứu, đơn thuốc và ảnh bao bì; mở hoặc xóa bản ghi. Dữ liệu thuộc phiên trình duyệt đang sử dụng.
6. **Hồ sơ / liên đơn:** tạo hồ sơ giả lập, gán đơn đã lưu, chọn nhiều đơn để rà soát tương tác chéo. Không đưa hồ sơ sức khỏe thật lên hệ thống.
7. **Cài đặt giao diện:** đổi sáng/tối; có thể bấm logo để về giao diện chính.

**Dữ liệu mẫu:** dùng ảnh tổng hợp với thông tin thử nghiệm hoặc nhập tên sản phẩm mẫu cho thao tác UI. Bộ kiểm thử backend sử dụng fixture hư cấu trong `tests/conftest.py`; các bản ghi tương tác giả lập chỉ dùng test phần mềm.

### 4.10. Cấu hình triển khai

| Thành phần | Cấu hình |
|---|---|
| Frontend | Vercel, root `frontend` trong repo triển khai riêng, build `npm run build`, output `dist` |
| Backend | Render, root `backend`, Python 3.12 |
| Build backend | `pip install -r requirements-deploy.txt` |
| Start backend | `python prepare_database.py && uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Health check | `/health` |
| Frontend API URL | `VITE_API_BASE_URL=https://thamthuoc-deploy.onrender.com` |
| Môi trường backend | `CLOUD_DEPLOY=1`, `LLM_EXPLAIN=0`, `OCR_INCLUDE_RAW_TEXT=0`, Groq key riêng và `CORS_ORIGINS` phù hợp origin Vercel |

Nếu triển khai ngay từ repo môn học, điều chỉnh root directory tới đúng `submissions/tra_cuu_thuoc_173820_n06/src/backend` hoặc `src/frontend` trong thư mục nhóm và cung cấp CSDL. Render Free có thể cold start; SQLite trên filesystem tạm không bảo đảm lưu lại hồ sơ/lịch sử qua restart hoặc redeploy.

**Health check và CI:** `GET /health` trả trạng thái app, DB, cấu hình OCR (200 khi ready, 503 nếu DB chưa sẵn sàng); ca BE01 trên DB giả lập đạt. Log backend hỗ trợ tìm lỗi. [Health check online](https://thamthuoc-deploy.onrender.com/health) cần xác nhận lại tại thời điểm chấm. Chưa có metric p50/p95, số liệu tải, tỷ lệ lỗi theo kỳ hoặc log CI chạy tất cả test tại SHA chấm; validator bài nộp không đồng nghĩa CI chạy bộ pytest. Chưa khẳng định có tag v1.0 hoặc dependency backend được khóa tuyệt đối. Khi cần kiểm tra lại, chạy test và build theo mục 4.8, lấy SHA thật, lưu log theo SHA.

## 5. Hướng phát triển Tuần 11–15

| Tuần | Mục tiêu | Đầu việc chính | Phụ trách | Tiêu chí hoàn thành | Trạng thái tính đến 29/12 |
|---|---|---|---|---|---|
| 11 | Chốt MVP và CI | Xác định yêu cầu, cấu trúc bài nộp, README, submission.json | Cả nhóm | Phạm vi và tài liệu cơ sở rõ ràng | ✅ Đã thực hiện |
| 12 | Tích hợp và kiểm thử | Kết nối UI/API/CSDL/Groq, triển khai demo, kiểm tra nghiệp vụ | TV02 backend, TV01 frontend; cả nhóm | Các luồng chính hoạt động trên demo | ✅ Đã thực hiện |
| 13 | Bảo mật, hiệu năng và AI | Rà OCR, dữ liệu, cảnh báo, kiểm thử, xác định hạn chế | TV02 backend/dữ liệu; cả nhóm kiểm thử | Có đánh giá OCR, coverage và giới hạn | ✅ Đã có kết quả; còn hạn chế |
| 14 | Review chéo và code freeze | Cập nhật giao diện, báo cáo 08–09/12, xử lý lỗi, góp ý, review chéo | Cả nhóm | Có bản review và phiên bản ổn định | ✅ Review chéo N28 đã hoàn thành (22/12); FE12 chưa xác nhận retest |
| 15 | Nghiệm thu và bảo vệ | Chạy test 16/12, khảo sát, RTM, AI_USAGE, OpenAPI, báo cáo, slide, video | TV01 frontend/slide, TV02 backend/dữ liệu, cả nhóm test/báo cáo | Bản nộp cuối có minh chứng, SHA thống nhất | ✅ Đã có tài liệu và minh chứng; chờ bảo vệ, còn hạn chế đã công bố |

**Timeline nộp bài và phản biện:**

- 15/11: lần pytest đầu gặp lỗi thu thập, chưa đạt.
- 08–09/12: cập nhật báo cáo, slide, trang tổng hợp sản phẩm; tiếp nhận góp ý.
- 16/12: chạy lại backend 99/99 lượt đạt sau sửa, frontend 14/15 ca, đánh giá OCR và tổng hợp 24 phản hồi; bổ sung tài liệu.
- 17–20/12: dự kiến khắc phục/retest FE12, hoàn thành review chéo, rà ảnh/video/demo, đồng bộ PR/Drive/PDF chấm.
- **20/12/2026, 23:59:** hạn nộp bản cuối theo thông báo của giảng viên.
- **22/12/2026:** bổ sung [review chéo N28](report/ReviewCheo_N28.md), [nhật ký kiểm tra mã nguồn](report/evidence/review_n28/SOURCE_REVIEW.md) và [trả lời 3 câu phản biện](PHAN_BIEN.md) trên PR #60. Review dựa trên demo và kiểm tra tĩnh, chưa chạy độc lập phần mềm N28.
- **23–25/12/2026:** chuẩn hóa 5 loại tài liệu cuối kỳ (slide, report, HDSD, poster A4, đánh giá cuối kỳ); hạn bổ sung phản biện 25/12, 23:59. Cần xác nhận file Teams/Drive cùng phiên bản.
- **29/12/2026:** gom 31 sơ đồ Draw.io, cập nhật report, README và minh chứng theo bộ chuẩn mới.
- **05/01/2027, 23:59:** hạn chung Đạt/Xuất sắc. Cần kiểm tra link, test trên commit chấm, checklist riêng một trang và mục lục minh chứng nâng cao; không đánh dấu đạt khi chưa kiểm chứng.

## 6. Nhóm & tuân thủ

- **Mã nhóm:** `173820_n06`, case study CS-10, slug `tra_cuu_thuoc`.
- **Mã thành viên công khai:** dùng mã `173820_n06_tv01` (TV01) và `173820_n06_tv02` (TV02) trong `submission.json` theo quy ước mới của thầy; kiểm tra schema/validator thực tế trước khi push. Bảng đối chiếu mã với tên/MSSV ở bản riêng Teams/Drive, không công khai.
- **TV01:** phụ trách frontend, giao diện, slide; **TV02:** phụ trách backend, dữ liệu, OCR/phân tích và một phần frontend. Cả hai cùng kiểm thử, làm báo cáo và tích hợp. [Bảng đóng góp](CONTRIBUTIONS.md).
- **Zero PII/PHI:** chỉ công khai tài liệu, mã nguồn và minh chứng đã ẩn danh hoặc dữ liệu tổng hợp; không đưa MSSV, email cá nhân, ảnh đơn có dữ liệu người bệnh, API key, token, mật khẩu hoặc `.env` vào repo công khai. Mã TV01/TV02 tương ứng thứ tự thành viên trong báo cáo riêng nộp giảng viên.
- **AI:** ChatGPT hỗ trợ yêu cầu, thiết kế, lập trình, gỡ lỗi, kiểm thử và tài liệu; Gemini Vision được thử nghiệm; Groq Vision phục vụ nhận diện ảnh, PaddleOCR/Ollama/Qwen là phương án local. Thông tin chi tiết và giới hạn tại [AI_USAGE.md](AI_USAGE.md).
- **Dữ liệu lớn (>10 MB):** [catalog.db.gz trên Google Drive](https://drive.google.com/file/d/1gCsG5EnoVkzjZTN2uChXIFo03jwb037i/view?usp=sharing), khoảng 25,4 MiB, để ngoài bài nộp; hướng dẫn lấy và khôi phục tại mục 4.5. Nguồn dự phòng: [thamthuoc-deploy](https://github.com/kanzz236/thamthuoc-deploy). Cần bảo đảm quyền truy cập cho giảng viên.
- **Giới hạn:** kết quả chỉ tham khảo; không có bản ghi tương tác không đồng nghĩa an toàn. Người dùng cần kiểm tra OCR, đọc nguồn và hỏi người có chuyên môn; không tự dùng, ngừng hay thay thuốc.
- **Phiên bản chấm:** ghi link PR và SHA/tag commit thực tế vào đầu bài đánh giá cuối kỳ; bảo đảm bản Teams, GitHub và Drive cùng phiên bản. Mốc tham chiếu trước cập nhật 29/12: `78db1fa7c0c40f2af4afb58e336c1d20482880d0`. Xác nhận lại sau push; không đặt hash giả.

## 7. Đối chiếu chuẩn Đạt / Xuất sắc

### 7.1. Mức Đạt — danh sách việc cần xác nhận trước hạn

| Yêu cầu | Minh chứng / vị trí | Trạng thái tài liệu và kiểm tra còn lại |
|---|---|---|
| 5 loại tài liệu; slide PPTX + PDF, report DOCX + PDF, HDSD, poster A4 PDF, đánh giá cuối kỳ PDF | Teams/Drive riêng; report có tài khoản demo, khảo sát và timeline trước tài liệu tham khảo | Có bộ tài liệu cuối kỳ; sau lần cập nhật report này cần xuất lại PDF, đối chiếu mới nhất trên Teams/Drive |
| Phản biện 3 câu, khai báo AI, mã thành viên | [PHAN_BIEN.md](PHAN_BIEN.md) · [AI_USAGE.md](AI_USAGE.md) · [submission.json](submission.json) | Có file phản biện/AI; kiểm tra mã tv* không chứa MSSV và validator |
| Demo và dữ liệu mẫu | [Website](https://thamthuoc.vercel.app/) · [Health](https://thamthuoc-deploy.onrender.com/health) · mục 4 | Không đăng nhập; cần kiểm tra link, thao tác và quyền tải danh mục trên cửa sổ ẩn danh |
| Link toàn bộ sơ đồ | [Draw.io, 31 tab](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) · cuối tài liệu tham khảo report Word | Đã tạo và gắn link; nhóm cần thử mở ẩn danh, xác nhận đúng file/version |
| Lệnh cài/chạy/test và bản được chấm | Mục 4, log pytest, PR #60 | Đã có lệnh và test nền; cần xác minh chạy máy sạch, SHA cuối, links/CI |
| RTM, ảnh thật, số liệu và lỗi đã biết | Mục 2, report, [RTM](report/RTM.md), [test](report/Test_Report_Final.md), [khảo sát](report/Survey_Report.md) | Có số liệu 16/12, còn FE12/OCR; rà ảnh và tính nhất quán giữa các bản, không dùng ảnh mockup |
| Secret và dữ liệu cá nhân | Mục 3.3, [bảo mật](report/Security_AI_Evaluation.md) | Không dùng secret/PII thật; cần rà toàn bộ repo và lịch sử |
| Checklist tự kiểm riêng một trang | Tài liệu bổ sung Teams/Drive theo bộ chuẩn | Chưa xác nhận checklist riêng; không dùng bảng README này thay thế checklist đã ký/xác nhận |

Tên 5 loại tài liệu riêng theo mẫu giảng viên: `173820_N06_slides.pptx` + `173820_N06_slides.pdf`, `173820_N06_report.docx` + `173820_N06_report.pdf`, hướng dẫn sử dụng `173820_N06_huong_dan_su_dung.pdf` (hoặc DOCX), `173820_N06_poster.pdf`, `173820_N06_danh_gia_cuoi_ky.pdf`. Đây là tên quy ước nộp Teams/Drive, không tự xác nhận các file đã upload. Bản report đầy đủ có thông tin thành viên chỉ nộp riêng; bản GitHub phải ẩn danh.

### 7.2. Mức Xuất sắc — danh mục minh chứng nâng cao

| Hạng mục | Vị trí kiểm chứng | Phạm vi thực tế |
|---|---|---|
| C4 C1–C3 (backend) và 3 ADR | [Draw.io](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing) · [ADR.md](report/architecture/ADR.md) · [kiến trúc](report/architecture/architecture.md) | Có C1–C3, ADR hồi cứu có phương án và hệ quả |
| Truy vết yêu cầu | [RTM](report/RTM.md) · [SRS](report/architecture/SRS%20v1.0.md) · [User Story](report/architecture/user_stories.md) · [BDD](report/architecture/BDD_Scenarios.md) | Có truy vết thiết kế/test, tiêu chí chấp nhận; rà trạng thái và ưu tiên chi tiết |
| ERD, API, lỗi | [ERD v1.1](report/architecture/Database_v1_1.md) · [models](src/backend/database/models.py) · [OpenAPI](report/architecture/openapi.json) · mục 3 | Đã có mô hình và OpenAPI snapshot; chưa xác nhận schema/deploy cuối, lỗi chưa thống nhất hoàn toàn |
| Kiểm thử tự động lõi | [Tests](src/backend/tests/) · [pytest](report/evidence/backend/pytest_after.txt) · [coverage](report/evidence/backend/coverage_after.xml) · [security run](report/evidence/security/security_after_pytest.txt) | 99/99, 60,8%; riêng bản sao vá 103/103; cần chạy lại SHA cuối |
| Bảo mật / phân quyền | [Security_AI_Evaluation](report/Security_AI_Evaluation.md) · mục 3.3 | Có test cách ly phiên/CORS/đầu vào và OWASP rút gọn; chưa audit chuyên sâu |
| CI và vận hành | [PR #60](https://github.com/fossbk-spec/ktpmud-project/pull/60) · [Health](https://thamthuoc-deploy.onrender.com/health) · [Query plan](report/evidence/database/query_plan.txt) | Có health check và query plan giả lập; chưa có log CI suite đầy đủ, metric hiệu năng thực |
| Phương pháp và phản hồi người dùng | [Survey_Report](report/Survey_Report.md) · [CSV](report/evidence/survey/survey_summary.csv) · mục 2.2 | N=24, phương pháp và giới hạn rõ; ưu tiên cải thiện tốc độ/dark mode, chưa có minh chứng đo lại thay đổi từ khảo sát |
| AI và lịch sử phát triển | [AI_USAGE](AI_USAGE.md) · [OCR](report/evidence/ocr/OCR_Evaluation.md) · [PR](https://github.com/fossbk-spec/ktpmud-project/pull/60) | Có mô tả việc dùng AI, ví dụ lỗi và kết quả kiểm chứng; chưa đối chiếu từng hoạt động AI với từng commit |

Mục lục minh chứng nâng cao riêng nộp Teams/Drive phải phản ánh đúng những hạng mục đã xác minh, không nhận đủ điểm vì chỉ liệt kê. Các đường dẫn repo tương đối phụ thuộc file đã chép vào PR; trước khi chấm, mở từng link và đối chiếu SHA mới.

## 8. Kiểm tra trước khi nộp bản bổ sung

Mở terminal tại gốc repo môn học (không phải thư mục nhóm), dùng lệnh:

```powershell
git status
python scripts/validate_submission.py submissions/tra_cuu_thuoc_173820_n06
git rev-parse HEAD
```

## Cấu trúc thư mục bài nộp

```text
submissions/tra_cuu_thuoc_173820_n06/
├── submission.json
├── README.md
├── AI_USAGE.md
├── CONTRIBUTIONS.md
├── PHAN_BIEN.md
├── report/
│   ├── ThamThuoc_Bao_cao_Final_GitHub.docx
│   ├── Test_Report_Final.md
│   ├── RTM.md
│   ├── Survey_Report.md
│   ├── Security_AI_Evaluation.md
│   ├── Project_Charter_Backlog.md
│   ├── ReviewCheo_N28.md
│   ├── architecture/
│   │   ├── images/
│   │   ├── SRS v1.0.md
│   │   ├── BDD_Scenarios.md
│   │   ├── user_stories.md
│   │   ├── usecase_specifications.md
│   │   ├── architecture.md
│   │   ├── database.md
│   │   ├── Database_v1_1.md
│   │   ├── ADR.md
│   │   ├── class_diagram.md
│   │   ├── sequence_diagrams.md
│   │   ├── api_documentation.md
│   │   ├── openapi.json
│   │   └── OpenAPI_Guide.md
│   └── evidence/
│       ├── backend/                # CSV, logs, JUnit, coverage, bản vá
│       ├── frontend/               # test report và screenshots
│       ├── security/               # kiểm thử bổ sung, trước/sau bản vá
│       ├── ocr/                    # ảnh đã cắt định danh, CSV, kết quả
│       ├── survey/                 # biểu đồ, số liệu, góp ý ẩn danh
│       ├── database/               # script và query plan
│       └── review_n28/             # ảnh demo và nhật ký đối chiếu mã nguồn
├── slides/
└── src/
    ├── backend/
    └── frontend/
```

### Danh mục tài liệu và minh chứng

| Tài liệu | Vị trí |
|---|---|
| Báo cáo Word bản công khai | [report/ThamThuoc_Bao_cao_Final_GitHub.docx](report/ThamThuoc_Bao_cao_Final_GitHub.docx) |
| SRS và BDD | [SRS](report/architecture/SRS%20v1.0.md), [BDD](report/architecture/BDD_Scenarios.md) |
| Kiến trúc, Use Case, Class, ERD, Sequence | [Draw.io — 31 sơ đồ](https://drive.google.com/file/d/1rMvmPPdYcgBykLbbSqpltTZYhwAthE3A/view?usp=sharing), [Architecture](report/architecture/), [ERD v1.1](report/architecture/Database_v1_1.md), [ADR](report/architecture/ADR.md) |
| Charter, Backlog, truy vấn CSDL | [Charter & Backlog](report/Project_Charter_Backlog.md), [Query plan](report/evidence/database/query_plan.txt) |
| Review chéo N28 | [ReviewCheo_N28.md](report/ReviewCheo_N28.md) · [Minh chứng mã nguồn](report/evidence/review_n28/SOURCE_REVIEW.md) · [Ảnh demo](report/evidence/review_n28/) |
| Phản biện cuối kỳ | [PHAN_BIEN.md](PHAN_BIEN.md) — trả lời 3 câu hỏi và minh chứng trong PR |
| OpenAPI / Swagger | [JSON](report/architecture/openapi.json), [Guide](report/architecture/OpenAPI_Guide.md) |
| Ma trận truy vết | [RTM](report/RTM.md) |
| Báo cáo kiểm thử | [Test Report Final](report/Test_Report_Final.md) |
| Bảo mật và đánh giá AI | [Security & AI Evaluation](report/Security_AI_Evaluation.md) |
| Báo cáo khảo sát | [Survey Report](report/Survey_Report.md) |
| Khai báo AI và đóng góp | [AI_USAGE](AI_USAGE.md), [CONTRIBUTIONS](CONTRIBUTIONS.md) |
| Slide và video | [slides/](slides/) và link tại mục 1 |

