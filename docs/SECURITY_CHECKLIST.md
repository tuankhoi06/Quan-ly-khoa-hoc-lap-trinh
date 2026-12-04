# Checklist bảo mật Web

| Hạng mục | Trạng thái | Minh chứng/ghi chú |
| --- | --- | --- |
| Password hashing | Đạt | BCrypt PasswordEncoder |
| JWT signature | Đạt | Secret bắt buộc tối thiểu 32 byte |
| Route authorization | Đạt | Spring Security + `@PreAuthorize` |
| Object ownership/IDOR | Đạt cho API user/progress/learning/assessment/payment | `CurrentUserService` kiểm tra self/admin |
| Prevent role injection | Đạt | Public registration ép role USER |
| Remove demo login bypass | Đạt | Không còn fallback bằng mật khẩu mẫu yếu |
| Quiz answer confidentiality | Đạt | USER không nhận trường answer; server chấm điểm |
| Bean validation | Đạt | Starter validation, constraint và `@Valid` |
| Error information leakage | Đạt | Lỗi 500 không trả stack trace; có incident ID |
| SQL injection | Đạt ở data layer hiện tại | JPA/repository parameterized query |
| XSS | Đạt ở luồng hiện tại | React escape text; không dùng `dangerouslySetInnerHTML` cho user content |
| CORS | Đạt | Allowlist origin qua environment |
| File upload | Đạt cơ bản | MIME + magic bytes + size + sanitized name |
| Secret management | Đạt trong source | `.env*` bị ignore; Compose bắt buộc secret |
| Automated security tests | Một phần | Owner/role tests đã có; nên bổ sung MockMvc/E2E |
| Rate limiting | Chưa | Nên thêm cho login, reset password, AI chat nếu public production |
| Browser token storage | Cần cải thiện production | Hiện localStorage; production nên cân nhắc HttpOnly Secure cookie |

## Kịch bản kiểm tra thủ công trước khi bảo vệ

1. Đăng nhập USER A, đổi `userId` trong URL/body thành USER B: phải nhận 403.
2. Gửi registration có `"role":"ADMIN"`: tài khoản lưu dưới role USER.
3. Gọi API tạo/sửa/xóa khóa học bằng USER: phải nhận 403.
4. Gọi API câu hỏi bằng USER: JSON không có trường `answer`.
5. Gửi điểm quiz giả: API không nhận `marks`, chỉ nhận map câu trả lời.
6. Upload file `.exe` đổi MIME thành ảnh/PDF: phải bị từ chối do magic bytes.
7. Khởi động backend không có JWT_SECRET: ứng dụng phải fail fast.
8. Kiểm tra Git trước khi push: không có `.env`, token, database password hoặc API key thật.
