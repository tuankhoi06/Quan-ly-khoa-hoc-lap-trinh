# Báo cáo kỹ thuật PROG3005 - CodePath LMS

## 1. Thông tin đề tài

- Học phần: Công nghệ lập trình Web.
- Mã học phần: PROG3005.
- Đề tài: Website quản lý khóa học lập trình trực tuyến.
- Sản phẩm: React SPA + Spring Boot REST API + PostgreSQL.

CodePath LMS được phát triển tiếp từ baseline của môn Công nghệ phần mềm. Phiên bản PROG3005 tập trung vào HTTP/REST, xử lý nghiệp vụ phía server, ORM, validation, xác thực/phân quyền, kiểm thử và triển khai.

## 2. Đối chiếu chuẩn đầu ra

| Nội dung đề cương | Minh chứng trong dự án |
| --- | --- |
| Request, response, QueryString, form | `@RequestBody`, `@RequestParam`, `@PathVariable`, multipart upload và response JSON |
| GET, POST, PUT, DELETE | Các controller khóa học, bài học, người dùng, tiến độ, quiz và file |
| RESTful Webservice và JSON | API dưới prefix `/api`, Swagger/OpenAPI, React gọi bằng Axios/fetch |
| Web MVC/framework tương đương | Spring MVC controller + React view + entity/DTO model |
| ORM và CRUD | Spring Data JPA/Hibernate với PostgreSQL |
| Migration | Flyway và file `V1__initialize_lms_schema.sql` |
| Validation và exception | Jakarta Bean Validation và `GlobalExceptionHandler` |
| Logging | SLF4J/Logback; lỗi không dự kiến có `incidentId` |
| JWT, role, claim | JWT filter, Spring Security, role `ADMIN`/`USER` và owner check |
| Frontend tích hợp backend | React service gọi REST API, tự gắn Bearer token |
| Kiểm thử | JUnit/Mockito/H2 và Jest; chạy tự động trong CI |
| Docker/CI-CD | Backend/frontend Dockerfile, Compose và GitHub Actions |
| AI-assisted | Groq AI Tutor và nhật ký sử dụng Codex có bước kiểm chứng |

## 3. Kiến trúc hệ thống

Hệ thống là modular monolith theo mô hình client-server:

1. React nhận thao tác người dùng và gửi HTTP request dạng JSON/multipart.
2. Spring Security kiểm tra Bearer JWT và dựng `SecurityContext`.
3. Controller binding request vào DTO/entity và kích hoạt validation.
4. Service kiểm tra quyền sở hữu, xử lý nghiệp vụ và transaction.
5. Repository dùng JPA/Hibernate truy cập PostgreSQL.
6. Controller trả HTTP status và JSON; exception được chuyển thành error response thống nhất.

Microservice và serverless là nội dung tổng quan trong đề cương, không được áp dụng cưỡng ép vì quy mô bài tập lớn phù hợp với modular monolith. Container hóa vẫn cho phép tách frontend, backend và database thành ba service triển khai.

## 4. HTTP và REST API

Các tài nguyên chính gồm `courses`, `users`, `learning`, `progress`, `questions`, `assessments`, `payments` và `files`.

Ví dụ luồng tạo khóa học:

```http
POST /api/courses
Authorization: Bearer <admin-jwt>
Content-Type: application/json

{
  "course_name": "Spring Boot REST API",
  "price": 500000,
  "instructor": "Giảng viên A"
}
```

- Thiếu JWT: `401 Unauthorized`.
- Role USER: `403 Forbidden`.
- Body không hợp lệ: `400 Bad Request` kèm `fieldErrors`.
- Thành công: trả tài nguyên đã tạo.

Response lỗi thống nhất có `timestamp`, `status`, `error`, `message`, `path`; lỗi ngoài dự kiến có thêm `incidentId` để tra log.

## 5. ORM và database migration

Các entity chính: User, Course, CourseLesson, Learning, Progress, LessonProgress, Questions, Assessment, Feedback, Discussion, CoursePayment và StoredFile.

Quan hệ tiêu biểu:

- User 1-n Learning; Course 1-n Learning.
- Course 1-n CourseLesson.
- User/Course có Progress; User/Lesson có LessonProgress.
- Course 1-n Questions; User/Course có Assessment.

Production dùng Flyway để tạo/nâng cấp schema; Hibernate chỉ `validate`. Test dùng H2 `create-drop`, không truy cập database thật.

## 6. Xác thực và phân quyền

Sau đăng nhập, backend ký JWT chứa subject email, `userId` và role. Mỗi request có header `Authorization: Bearer ...` được `JwtAuthTokenFilter` xác thực.

Phân quyền có hai lớp:

- Route/method: thao tác quản trị dùng `hasRole('ADMIN')`.
- Object ownership: hồ sơ, tiến độ, đăng ký, assessment và payment chỉ dành cho chính chủ hoặc admin.

Đăng ký public luôn gán role USER, dù client cố gửi role ADMIN. Tài khoản demo chỉ được seed khi `DEMO_DATA_ENABLED=true`; không có login bypass bằng mật khẩu hard-code.

## 7. Validation, exception và logging

Các DTO kiểm tra UUID bắt buộc, email, chuỗi trống, giới hạn độ dài và số không âm. Validation chạy trước business logic.

`GlobalExceptionHandler` xử lý:

- JSON/validation sai: 400.
- Chưa xác thực: 401.
- Không có quyền: 403.
- Không tìm thấy: 404.
- Trùng/ràng buộc dữ liệu: 409.
- Lỗi ngoài dự kiến: 500 và incident ID.

## 8. Biện pháp bảo mật Web

- IDOR: dùng `CurrentUserService` so sánh ID trong JWT với tài nguyên yêu cầu.
- Broken Authentication: bỏ login fallback; secret và demo password lấy từ environment.
- SQL Injection: repository/JPA query có parameter, không nối input vào SQL.
- XSS: React escape nội dung mặc định; không render HTML do người dùng gửi.
- Quiz integrity: endpoint câu hỏi không trả answer cho USER; điểm được tính ở backend.
- Upload: allowlist MIME, kiểm tra magic bytes, giới hạn kích thước, làm sạch tên file.
- CORS: allowlist origin qua environment.

## 9. Kiểm thử và CI

Backend test bao phủ:

- Spring context với database test độc lập.
- User không đọc dữ liệu của user khác; admin được phép.
- Client không thể tự đăng ký role ADMIN.
- Quiz được chấm theo đáp án server.
- Validation từ chối đăng ký/enrollment sai.

Frontend test kiểm tra đăng nhập thành công lưu session và đăng nhập sai không tạo token.

GitHub Actions chạy test/build trên push và pull request, sau đó build image backend/frontend.

## 10. Triển khai

`compose.yml` khởi động PostgreSQL, Spring Boot và Nginx phục vụ React. Password và JWT secret là biến bắt buộc trong `.env`; file này bị loại khỏi Git.

Đề cương cho phép demo bằng localhost, vì vậy Compose là phương án demo chính. Khi đưa lên host, cần đổi API URL, CORS origin, database URL và toàn bộ secret production.

## 11. AI và trách nhiệm

AI được dùng để rà soát yêu cầu, gợi ý thay đổi, sinh bản nháp code/test/tài liệu và hỗ trợ debug. Mọi đầu ra được kiểm chứng bằng đọc diff, Maven test, Jest test và production build. Chi tiết nằm trong `AI_USAGE.md`.

## 12. Giới hạn và hướng phát triển

- Bổ sung nhiều integration test/MockMvc và E2E browser test.
- Đưa JWT sang HttpOnly secure cookie nếu triển khai production công khai.
- Dùng object storage thay vì database cho file lớn.
- Thêm rate limiting cho login, reset password và AI chat.
- Thêm metrics/tracing và quy trình deploy cloud nếu lớp yêu cầu.
