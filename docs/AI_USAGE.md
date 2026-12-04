# Nhật ký sử dụng AI - PROG3005

## Nguyên tắc

- AI là trợ lý kỹ thuật, không phải nguồn xác nhận cuối cùng.
- Không đưa database password, JWT secret, API key hoặc dữ liệu cá nhân vào prompt.
- Mọi thay đổi AI đề xuất phải được đọc diff và chạy test/build.
- Không tuyên bố đã kiểm thử hoặc triển khai nếu chưa có bằng chứng lệnh chạy.

## Nhật ký

| Ngày | Công cụ | Mục đích | Đầu ra được dùng | Cách kiểm chứng |
| --- | --- | --- | --- | --- |
| 02/08/2026 | Codex | Đọc đề cương và audit baseline CNPM | Ma trận thiếu/đủ, danh sách rủi ro | Đọc đủ 11 trang PDF, rà controller/config/test và chạy build/test baseline |
| 06/08/2026 | Codex | Đồng bộ thay đổi CNPM sang bản Web | Gộp API file/media và tài liệu mới | So sánh hash; giữ riêng các file Web bị xung đột |
| 06/08/2026 | Codex | Sửa bảo mật và validation | Owner check, bỏ login bypass, server-side quiz scoring, DTO constraints | Maven compile/test và Jest test |
| 06/08/2026 | Codex | Thiết kế database/test/DevOps | Flyway, H2 profile, Docker Compose, GitHub Actions | Spring context dùng H2; test/build local; đọc cấu hình action chính thức |
| 06/08/2026 | Codex | Viết tài liệu PROG3005 | README, báo cáo, API matrix, checklist | Đối chiếu lại với code và đề cương |

## Ví dụ quyết định có kiểm chứng

### Quyền sở hữu dữ liệu

AI phát hiện nhiều endpoint tin `userId` do client gửi. Đề xuất cuối cùng không chỉ ẩn nút ở frontend mà kiểm tra ID trong JWT tại backend. Test xác nhận USER bị từ chối khi truy cập ID khác và ADMIN được phép.

### Quiz

Baseline gửi đáp án đúng xuống trình duyệt và nhận `marks` do client tính. AI đề xuất đổi request thành map câu trả lời, ẩn answer với USER và tính điểm trong service. Unit test sử dụng đáp án lưu ở repository để xác nhận kết quả.

### Database test

Baseline test kết nối PostgreSQL thật nên thất bại khi thiếu credential. Giải pháp được kiểm chứng là profile `test` dùng H2 in-memory, tắt Flyway trong test và để Hibernate `create-drop`; production vẫn dùng PostgreSQL + Flyway + `validate`.

## Trách nhiệm của nhóm

Nhóm chịu trách nhiệm đọc, hiểu và giải thích được từng thay đổi khi vấn đáp. Nhật ký này chỉ ghi nhận những thao tác đã thực hiện; không dùng AI để tạo bằng chứng giả hoặc che giấu nguồn gốc baseline CNPM.
