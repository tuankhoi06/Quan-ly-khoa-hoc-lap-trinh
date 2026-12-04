# Ma trận API chính

Ký hiệu: Public = không cần đăng nhập; Owner = chính chủ hoặc Admin; User = USER/ADMIN; Admin = chỉ ADMIN.

| Method | Endpoint | Quyền | Mục đích |
| --- | --- | --- | --- |
| POST | `/api/auth/register` | Public | Đăng ký; server luôn gán role USER |
| POST | `/api/auth/login` | Public | Xác thực và trả JWT |
| GET | `/api/auth/verify-email` | Public | Xác thực token email |
| POST | `/api/auth/forgot-password` | Public | Yêu cầu reset password |
| POST | `/api/auth/reset-password` | Public | Đặt mật khẩu mới |
| GET | `/api/courses` | Public | Danh sách khóa học |
| GET | `/api/courses/{id}` | Public | Chi tiết khóa học |
| POST | `/api/courses` | Admin | Tạo khóa học |
| PUT | `/api/courses/{id}` | Admin | Sửa khóa học |
| DELETE | `/api/courses/{id}` | Admin | Xóa khóa học |
| GET | `/api/courses/{courseId}/lessons` | Public | Danh sách bài học |
| POST/PUT/DELETE | `/api/courses/**/lessons/**` | Admin | CRUD bài học |
| GET | `/api/users/{id}` | Owner | Hồ sơ người dùng |
| PUT | `/api/users/{id}` | Owner | Sửa hồ sơ |
| DELETE | `/api/users/{id}` | Admin | Xóa người dùng |
| GET | `/api/users` | Admin | Danh sách người dùng |
| GET | `/api/learning/{userId}` | Owner | Khóa học đã đăng ký |
| POST | `/api/learning` | Owner | Đăng ký khóa học |
| DELETE | `/api/learning/{id}` | Owner | Hủy đăng ký |
| GET/PUT | `/api/progress/**` | Owner | Tiến độ tổng quát |
| GET/PUT | `/api/lesson-progress/**` | Owner | Tiến độ từng bài |
| GET | `/api/questions/course/{courseId}` | User | Câu hỏi; answer chỉ hiện với Admin |
| POST/PUT/DELETE | `/api/questions/**` | Admin | CRUD câu hỏi |
| POST | `/api/assessments/add/{userId}/{courseId}` | Owner | Server chấm và lưu điểm |
| GET | `/api/assessments/**/{userId}/**` | Owner | Xem kết quả |
| POST | `/api/payments/course` | Owner | Tạo đơn thanh toán |
| GET | `/api/payments/{paymentId}` | Owner | Xem đơn thanh toán |
| POST | `/api/payments/sepay-webhook` | API key | Webhook SePay |
| POST | `/api/files/images` | Admin | Upload ảnh |
| POST | `/api/files/documents` | Admin | Upload PDF |
| GET | `/api/files/{fileId}` | Public | Tải tài liệu công khai |
| POST | `/api/ai-chat` | User | Hỏi AI Tutor |

Swagger đầy đủ khi backend chạy: `http://localhost:8080/swagger-ui/index.html`.
