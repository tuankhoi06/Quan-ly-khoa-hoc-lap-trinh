# CodePath LMS - Bài tập lớn Công nghệ lập trình Web

CodePath LMS là website quản lý và học các khóa học lập trình trực tuyến, được hoàn thiện cho học phần **PROG3005 - Công nghệ lập trình Web (2026)**.

Dự án sử dụng Spring Boot/Spring MVC là framework phía máy chủ tương đương .NET Core theo đề cương học phần. Frontend React giao tiếp với backend qua REST API và JSON.

## Chức năng

### Học viên

- Đăng ký, xác thực email, đăng nhập JWT và đăng nhập Google.
- Xem, tìm kiếm, lọc và đăng ký khóa học.
- Xem video, tài liệu, lưu tiến độ từng bài học.
- Làm quiz; đáp án và điểm được xử lý ở server.
- Xem kết quả, chứng chỉ, phản hồi và thảo luận.
- Sử dụng AI Tutor qua Groq API.

### Quản trị viên

- Dashboard thống kê người dùng, khóa học và lượt đăng ký.
- CRUD khóa học, bài học, câu hỏi và tài liệu.
- Quản lý người dùng.
- Tải ảnh/PDF có kiểm tra loại tệp, chữ ký tệp và dung lượng.

## Công nghệ

- Frontend: React 18, React Router, Ant Design, Tailwind CSS, Axios/fetch.
- Backend: Java 17, Spring Boot 3, Spring MVC, Spring Security, JWT.
- Data: Spring Data JPA, Hibernate, PostgreSQL/Supabase, Flyway.
- API: REST, JSON, Swagger/OpenAPI.
- Test: JUnit 5, Mockito, H2 test profile, Jest/Testing Library.
- DevOps: Docker, Docker Compose và GitHub Actions.

## Kiến trúc

```text
React SPA
   |
   | HTTP/JSON + Bearer JWT
   v
Spring MVC Controller
   v
Service / validation / authorization
   v
Spring Data JPA Repository
   v
PostgreSQL
```

Backend được chia theo `controller`, `service`, `repository`, `entity`, `dto`, `security` và `exception`. Flyway quản lý schema tại `backend/src/main/resources/db/migration`.

## Chạy bằng Docker Compose

Yêu cầu Docker Desktop/Docker Engine có Compose.

```powershell
Copy-Item .env.docker.example .env
# Sửa toàn bộ password/secret trong .env trước khi chạy.
docker compose up --build
```

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8080`
- Swagger: `http://localhost:8080/swagger-ui/index.html`

`DEMO_DATA_ENABLED=true` chỉ được dùng trong Compose/local demo. Mật khẩu demo bắt buộc lấy từ biến môi trường; source code không chứa đường tắt đăng nhập.

## Chạy thủ công

### Backend

Yêu cầu Java 17+ và PostgreSQL/Supabase.

```powershell
cd backend
Copy-Item .env.example .env.local
# Điền DB_URL, DB_PASSWORD, JWT_SECRET và các cấu hình cần dùng.
.\run-local.ps1
```

Mặc định Flyway chạy migration và Hibernate dùng `ddl-auto=validate`.

### Frontend

```powershell
cd frontend
npm.cmd ci --cache .\.npm-cache
npm.cmd start
```

API URL được cấu hình bằng `REACT_APP_API_BASE_URL`, mặc định là `http://localhost:8080`.

## Backend trên Render, frontend chạy local

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/huybitvvt/web_final)

Blueprint `render.yaml` chỉ tạo backend. Trong lần tạo đầu tiên, nhập các biến bắt buộc:

- `DB_URL`: JDBC URL của PostgreSQL/Supabase, bắt đầu bằng `jdbc:postgresql://`.
- `DB_USERNAME`, `DB_PASSWORD`: tài khoản database.
- `ADMIN_PASSWORD`, `DEMO_USER_PASSWORD`: mật khẩu demo đủ mạnh.

`JWT_SECRET` được Render tự sinh; không nhập hoặc commit secret vào repository. Nên dùng database riêng cho môn Web hoặc sao lưu database CNPM trước lần chạy Flyway đầu tiên.

Sau khi Render báo `Live`, sao chép URL dạng `https://...onrender.com` và chạy frontend:

```powershell
cd frontend
powershell.exe -ExecutionPolicy Bypass -File .\run-local.ps1 `
  -Port 3001 `
  -ApiBaseUrl https://<ten-service>.onrender.com
```

## Kiểm thử và build

```powershell
cd backend
.\mvnw.cmd --no-transfer-progress test

cd ..\frontend
$env:CI='true'
npm.cmd test -- --watchAll=false
npm.cmd run build
```

Backend test sử dụng H2 in-memory và không đọc credential Supabase. CI chạy backend test, frontend test/build rồi build hai container.

## Bảo mật chính

- Mật khẩu mã hóa BCrypt; JWT secret tối thiểu 32 byte.
- Role `ADMIN`/`USER` và kiểm tra quyền ở route lẫn method.
- API dữ liệu cá nhân kiểm tra người đang đăng nhập là chính chủ hoặc admin.
- Client không nhận đáp án quiz; server tự tính điểm.
- DTO validation và response lỗi thống nhất.
- JPA query có tham số; không ghép chuỗi SQL từ input.
- Secret/API key chỉ lấy từ biến môi trường.

## Tài liệu PROG3005

- [Báo cáo kỹ thuật](docs/PROG3005_REPORT.md)
- [Ma trận API](docs/API_MATRIX.md)
- [Checklist bảo mật](docs/SECURITY_CHECKLIST.md)
- [Báo cáo kiểm thử](docs/TEST_REPORT_PROG3005.md)
- [Nhật ký sử dụng AI](docs/AI_USAGE.md)

## Nguồn gốc và liêm chính học thuật

Phiên bản này sử dụng CodePath LMS của môn Công nghệ phần mềm làm baseline. Phần dành riêng cho PROG3005 gồm validation, chuẩn hóa exception, kiểm soát IDOR, chấm quiz phía server, Flyway, test profile/test tự động, Docker Compose, CI và tài liệu Web. Việc tái sử dụng baseline phải được công khai với giảng viên và tuân thủ quy định của lớp học phần.

Không commit hoặc nộp `.env`, `.env.local`, API key, password database, `node_modules`, `target`, `build` và file log.
