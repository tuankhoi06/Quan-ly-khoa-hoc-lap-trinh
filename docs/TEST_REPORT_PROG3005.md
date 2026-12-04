# Báo cáo kiểm thử PROG3005

Ngày kiểm tra: 06/08/2026.

## Môi trường

- Backend: Spring Boot 3.2.1, Maven Wrapper, Java source target 17.
- Test database: H2 in-memory, profile `test`.
- Database integration: PostgreSQL 16 Alpine trong Docker.
- Frontend: React Scripts/Jest, Node.js/npm trên máy phát triển.

## Kết quả tự động

| Thành phần | Lệnh | Kết quả |
| --- | --- | --- |
| Backend | `backend\\mvnw.cmd --no-transfer-progress test` | PASS: 7 test, 0 failure, 0 error |
| Frontend | `npm.cmd test -- --watchAll=false` | PASS: 2 test, 0 failure |
| Frontend production build | `npm.cmd run build` | PASS: compiled successfully |
| Compose syntax | `docker compose config --quiet` | PASS |
| Container images | `docker compose build backend frontend` | PASS: build được cả hai image |
| PostgreSQL migration | Chạy backend image với PostgreSQL 16 sạch | PASS: Flyway tạo 14 bảng nghiệp vụ |
| Schema validation | Khởi động Spring Boot với `ddl-auto=validate` | PASS: ứng dụng khởi động, không lệch mapping Hibernate |

## Test backend

| Nhóm | Kịch bản |
| --- | --- |
| Context | Toàn bộ Spring context khởi động bằng database test độc lập |
| Authorization | USER chỉ truy cập chính mình; ADMIN truy cập được user khác |
| Registration | Payload cố gán ADMIN vẫn được lưu dưới USER và inactive |
| Assessment | Server tính đúng 100% từ hai đáp án lưu trong repository |
| Validation | Email/password/username sai bị từ chối |
| Validation | Enrollment thiếu userId/courseId bị từ chối |

## Test frontend

| Kịch bản | Kết quả mong đợi |
| --- | --- |
| Login thành công | Lưu token và role vào session localStorage |
| Login thất bại | Không tạo token và trả lỗi |

## Kiểm thử thủ công còn phải thực hiện khi demo

- Chạy giao diện full stack bằng Compose và kiểm tra Swagger trên trình duyệt.
- Đăng nhập hai USER để kiểm tra IDOR qua HTTP thật.
- CRUD khóa học/bài học bằng ADMIN và từ chối USER.
- Upload ảnh/PDF hợp lệ và tệp giả mạo.
- Kiểm tra luồng email/Google/Groq/SePay khi có credential sandbox tương ứng.
