# Nội dung slide thuyết trình cuối kỳ - CodePath LMS

## Slide 1 - Trang bìa

**CODEPATH LMS**
**Hệ thống quản lý khóa học lập trình trực tuyến**

- Học phần: Công nghệ phần mềm
- Lớp học phần: CNPM-IT2
- Giảng viên hướng dẫn: Nguyễn Việt Hưng
- Nhóm thực hiện: Nhóm 2

*(Chèn logo CodePath và một ảnh giao diện trang chủ vào đây)*

---

## Slide 2 - Thành viên và phân công

| Thành viên | Vai trò chính | Nội dung phụ trách |
| --- | --- | --- |
| Nguyễn Thanh Hồng | PM/BA/Docs | Làm rõ phạm vi, Product Vision, user story, tổng hợp tài liệu và nội dung báo cáo |
| Bùi Quốc Việt | Scrum Master/Jira Manager | Tổ chức backlog, Sprint, cập nhật Jira và theo dõi tiến độ công việc |
| Nguyễn Doãn Huy | Backend Developer | Spring Boot, JWT, phân quyền, API khóa học, bài học, tiến độ, quiz, thanh toán và chứng chỉ |
| Vũ Thị Thu Hướng | Frontend Developer | ReactJS, trang công khai, không gian học, dashboard quản trị, quiz, hồ sơ và chứng chỉ |
| Đào Nguyên Anh | QA/Tester, Database/DevOps | Supabase, test case, kiểm thử luồng, cấu hình local/Render và tổng hợp lỗi |

---

## Slide 3 - Bối cảnh và lý do chọn đề tài

- Tài liệu học lập trình thường nằm rải rác ở YouTube, PDF, GitHub và nhiều website khác nhau.
- Người học khó theo dõi mình đã học đến đâu, bài nào còn dang dở và kết quả cuối khóa ra sao.
- Người quản trị cũng cần một nơi thống nhất để cập nhật khóa học, chương, bài học và câu hỏi.
- Từ nhu cầu đó, nhóm em xây dựng CodePath LMS để gom nội dung học tập và quá trình quản lý vào cùng một hệ thống.

---

## Slide 4 - Mục tiêu và phạm vi

- Xây dựng website học lập trình có frontend, backend và cơ sở dữ liệu hoạt động thực tế.
- Tổ chức khóa học theo cấu trúc **Khóa học → Chương → Bài học**.
- Theo dõi tiến độ từng bài, làm bài kiểm tra cuối khóa và cấp chứng chỉ PDF.
- Hỗ trợ quản trị nội dung, người dùng, câu hỏi và dữ liệu học tập.
- Tích hợp xác thực, chatbot AI, email, Google OAuth2 và thanh toán thử nghiệm.
- Phiên bản hiện tại có hai vai trò chính là `ADMIN` và `USER`; vai trò Instructor là hướng mở rộng.

---

## Slide 5 - Đối tượng sử dụng

**Học viên**

- Tìm kiếm, lọc và xem thông tin khóa học.
- Thanh toán hoặc đăng ký khóa học, học theo chương và bài.
- Xem video, trả lời câu hỏi từng bài và theo dõi tiến độ.
- Làm bài kiểm tra cuối khóa, xem kết quả và tải chứng chỉ.
- Hỏi chatbot AI khi cần giải thích kiến thức hoặc hỗ trợ sử dụng hệ thống.

**Quản trị viên**

- Quản lý người dùng, khóa học, bài học và câu hỏi.
- Theo dõi số liệu tổng quan và dữ liệu đăng ký học.

---

## Slide 6 - Các chức năng đã hoàn thành

- Đăng ký, xác thực email, đăng nhập email/mật khẩu và Google OAuth2.
- Quên mật khẩu, gửi email reset và đặt lại mật khẩu.
- Danh mục khóa học, tìm kiếm, lọc, xem chi tiết và ghi danh.
- Dashboard quản trị khóa học, bài học, người dùng và câu hỏi.
- Học bằng video YouTube, lưu tiến độ từng bài và tổng hợp tiến độ khóa học.
- Quiz từng bài, bài kiểm tra cuối khóa, lưu assessment và xuất chứng chỉ PDF.
- Chatbot AI, thảo luận, phản hồi và thanh toán VietQR/SePay.

*(Chèn ảnh ghép: `bao-cao-assets/screenshots/02-danh-sach-khoa-hoc.png`, `04-dashboard-quan-tri.png`, `08-chi-tiet-bai-hoc.png`)*

---

## Slide 7 - Quy trình phát triển Agile/Scrum

- Nhóm quản lý yêu cầu dưới dạng Epic, User Story và task trên Jira.
- Công việc đi qua các trạng thái: `To Do → In Progress → In Review → Done`.
- Mỗi story được phân theo nhóm `[DB]`, `[BE]`, `[FE]` và có tiêu chí hoàn thành cụ thể.
- Sau mỗi lần chạy thử, nhóm cập nhật backlog, sửa lỗi và điều chỉnh mô tả theo đúng sản phẩm đã làm.
- Git và GitHub được dùng để quản lý phiên bản và phối hợp mã nguồn.

*(Chèn ảnh Jira Backlog/Board của nhóm và hình `bao-cao-assets/diagrams/12-ke-hoach-trien-khai.png` vào đây)*

---

## Slide 8 - Công nghệ sử dụng

| Thành phần | Công nghệ |
| --- | --- |
| Frontend | ReactJS 18, React Router, Axios, TailwindCSS, Ant Design |
| Backend | Spring Boot 3, Spring Security, Spring Data JPA, Maven |
| Xác thực | JWT, PasswordEncoder, Google OAuth2, Gmail SMTP |
| Cơ sở dữ liệu | Supabase PostgreSQL, Hibernate/JPA |
| Video và PDF | YouTube Player, html2canvas, jsPDF |
| Trí tuệ nhân tạo | Groq API, model `llama-3.3-70b-versatile` |
| Thanh toán | VietQR và webhook SePay |
| Triển khai | Render, Supabase Session Pooler |

---

## Slide 9 - Kiến trúc tổng thể

- ReactJS chịu trách nhiệm hiển thị giao diện và quản lý trạng thái phía người dùng.
- Frontend trao đổi với Spring Boot thông qua REST API và dữ liệu JSON.
- Backend xử lý nghiệp vụ, xác thực JWT, kiểm tra quyền và truy cập dữ liệu bằng JPA.
- Supabase PostgreSQL lưu tài khoản, khóa học, bài học, tiến độ, kết quả và thanh toán.
- Các dịch vụ Groq, Google, Gmail và SePay được kết nối qua backend để không lộ khóa bí mật.

*(Chèn hình `bao-cao-assets/diagrams/01-kien-truc-tong-the.png` vào đây)*

---

## Slide 10 - Biểu đồ Use Case tổng quát

- Học viên thực hiện các luồng: xác thực tài khoản, xem khóa học, ghi danh, học bài, làm bài kiểm tra và nhận chứng chỉ.
- Quản trị viên quản lý người dùng, khóa học, chương, bài học và câu hỏi.
- Cả hai nhóm đều sử dụng các chức năng xác thực phù hợp với quyền của mình.
- Chatbot, thanh toán, phản hồi và dữ liệu tiến độ là các chức năng hỗ trợ cho luồng học tập chính.

*(Chèn hình `bao-cao-assets/diagrams/02-use-case-tong-quat.png` vào đây)*

---

## Slide 11 - Quy trình học một khóa học

- Học viên đăng nhập và mở một khóa học đã đăng ký.
- Người học chọn chương, bài học và xem video YouTube.
- Nếu chưa đạt 90%, hệ thống lưu mốc xem mới nhất để tiếp tục vào lần sau.
- Khi đạt từ 90%, bài được đánh dấu hoàn thành và phần câu hỏi ôn tập được ghi nhận.
- Sau khi hoàn thành các bài, học viên làm bài kiểm tra cuối khóa và nhận chứng chỉ nếu đạt yêu cầu.

*(Chèn hình `bao-cao-assets/diagrams/03-hoat-dong-hoc-tap.png` vào đây)*

---

## Slide 12 - Thiết kế backend

- `Controller` nhận HTTP request và trả response cho frontend.
- `Service` xử lý quy tắc nghiệp vụ, transaction và các dịch vụ tích hợp.
- `Repository` dùng Spring Data JPA để truy vấn PostgreSQL.
- `Entity` ánh xạ bảng dữ liệu; `DTO` định nghĩa dữ liệu vào và ra của API.
- Cấu trúc theo lớp giúp thay đổi nghiệp vụ mà không ảnh hưởng toàn bộ hệ thống.

*(Chèn hình `bao-cao-assets/diagrams/09-so-do-thanh-phan.png` vào đây)*

---

## Slide 13 - Biểu đồ lớp miền nghiệp vụ

- `User` và `Course` liên kết với nhau thông qua bản ghi ghi danh `Learning`.
- Một `Course` có nhiều `CourseLesson` và nhiều câu hỏi cuối khóa.
- `LessonProgress` nối học viên với từng bài học để lưu thời gian xem và trạng thái hoàn thành.
- `Assessment` lưu kết quả kiểm tra; `CoursePayment` lưu yêu cầu và trạng thái thanh toán.

*(Chèn hình `bao-cao-assets/diagrams/10-bieu-do-lop-mien.png` vào đây)*

---

## Slide 14 - Thiết kế cơ sở dữ liệu

- Hệ thống sử dụng Supabase PostgreSQL và UUID cho phần lớn khóa chính.
- `learning` tách quan hệ nhiều - nhiều giữa người dùng và khóa học.
- `course_lessons` lưu bài học theo chương và thứ tự trong khóa học.
- `lesson_progress` có cặp `(user_id, lesson_id)` duy nhất để tránh trùng tiến độ.
- `questions`, `assessment` và `course_payments` phục vụ đánh giá và thanh toán.
- Các bảng hỗ trợ khác gồm `progress`, `feedback`, `discussion` và các bảng token xác thực.

*(Chèn hình `bao-cao-assets/diagrams/08-erd-co-so-du-lieu.png` vào đây)*

---

## Slide 15 - Xác thực và bảo mật

- Mật khẩu được mã hóa bằng `PasswordEncoder`, không lưu hoặc trả về ở dạng văn bản thuần.
- Khi đăng nhập thành công, backend cấp JWT có thông tin người dùng, vai trò và thời gian hết hạn.
- Frontend gửi token trong header `Authorization: Bearer ...` đối với API được bảo vệ.
- Spring Security phân quyền các endpoint theo `ADMIN` và `USER`.
- Hệ thống còn hỗ trợ xác thực email, Google OAuth2 và token đặt lại mật khẩu có thời hạn.
- Phiên bản hiện tại tập trung vào access token; refresh token hoàn chỉnh chưa được triển khai.

*(Chèn hình `bao-cao-assets/diagrams/04-tuan-tu-dang-nhap-jwt.png` vào đây)*

---

## Slide 16 - Nội dung bài học và tiến độ 90%

- Mỗi khóa học được chia thành chương và bài; mỗi bài sử dụng một video YouTube.
- Bài học có thể kèm tài liệu, source code, một câu trắc nghiệm ôn tập và một câu tự luận.
- Frontend gửi `playedTime` và `duration` tới `PUT /api/lesson-progress/update`.
- Backend luôn giữ mốc xem lớn nhất, vì vậy tải lại trang hoặc tua lùi không làm mất tiến độ đã đạt.
- Bài học được đánh dấu `completed` khi `playedTime / duration ≥ 90%`.
- Ngưỡng 90% tạo khoảng dung sai cho đoạn kết video và sai lệch nhỏ của trình phát.

*(Chèn hình `bao-cao-assets/diagrams/05-tuan-tu-tien-do-90.png` vào đây)*

---

## Slide 17 - Quiz, assessment và chứng chỉ

- Câu hỏi từng bài giúp học viên ôn lại nội dung ngay sau khi xem video.
- Sau khi học xong khóa học, học viên làm bài kiểm tra tổng hợp gồm các câu trắc nghiệm.
- Kết quả được lưu trong `assessment` và hiển thị tại trang hồ sơ học viên.
- Khi đạt yêu cầu, hệ thống tạo chứng chỉ có tên học viên, khóa học, điểm và mã chứng chỉ.
- Chứng chỉ được chuyển từ giao diện HTML sang PDF bằng `html2canvas` và `jsPDF`.

*(Chèn ảnh `bao-cao-assets/screenshots/11-bai-kiem-tra-cuoi-khoa.png` và ảnh chứng chỉ PDF vào đây)*

---

## Slide 18 - Chatbot AI hỗ trợ học tập

- Chatbot được đặt dưới dạng widget để học viên có thể hỏi ngay trong quá trình sử dụng hệ thống.
- Nội dung hỗ trợ gồm giải thích khái niệm, gợi ý sửa lỗi, thuật toán, frontend, backend, database và DevOps.
- Chatbot có thể đưa ví dụ ngắn, gợi ý hướng giải bài và hướng dẫn sử dụng CodePath LMS.
- Hội thoại được lưu ở trình duyệt để giữ ngữ cảnh gần nhất và có thể xóa khi người dùng cần.
- Câu trả lời mang tính hỗ trợ; giao diện nhắc người học kiểm chứng bằng tài liệu và kết quả chạy code.

*(Chèn ảnh `bao-cao-assets/screenshots/09-chatbot-ai.png` vào đây)*

---

## Slide 19 - Cách chatbot AI hoạt động

**Luồng kết nối**

- `ChatWidget → POST /api/ai-chat → AiChatController → AiChatService → Groq API`.
- Backend kiểm tra câu hỏi, rút gọn lịch sử và thêm system prompt trước khi gọi Groq.
- API key chỉ được cấu hình ở backend thông qua biến môi trường `GROQ_API_KEY`.

**Model và cấu hình hiện tại**

- Model: `llama-3.3-70b-versatile`.
- API: `https://api.groq.com/openai/v1/chat/completions`.
- Câu hỏi tối đa 2.500 ký tự; dùng tối đa 8 tin nhắn lịch sử gần nhất.
- Mỗi tin lịch sử tối đa 1.200 ký tự; `temperature = 0.35`; `max_tokens = 900`.

**Nguồn câu trả lời**

- Câu trả lời dựa trên kiến thức của model Groq, system prompt và lịch sử hội thoại được gửi lên.
- Phiên bản hiện tại chưa đọc trực tiếp PostgreSQL, PDF, video hoặc source code của khóa học; chưa phải hệ thống RAG.
- System prompt chỉ định hướng giới hạn chủ đề, không bảo đảm mọi câu trả lời đều hoàn toàn chính xác.

*(Chèn hình `bao-cao-assets/diagrams/06-tuan-tu-chatbot-ai.png` vào đây)*

---

## Slide 20 - Thanh toán và ghi danh

- Backend tạo `CoursePayment` ở trạng thái `PENDING`, sinh mã bắt đầu bằng `LMS` và trả VietQR.
- Học viên chuyển khoản đúng số tiền và nội dung thanh toán.
- SePay gửi webhook tới `POST /api/payments/sepay-webhook`.
- Backend kiểm tra API key, mã thanh toán, số tiền, loại giao dịch và mã giao dịch.
- Khi hợp lệ, thanh toán chuyển sang `PAID`; hệ thống tạo `Learning` và `Progress` để mở khóa học.
- Frontend định kỳ gọi `GET /api/payments/{paymentId}` để cập nhật trạng thái cho học viên.

*(Chèn hình `bao-cao-assets/diagrams/07-tuan-tu-thanh-toan-sepay.png` vào đây)*

---

## Slide 21 - Triển khai và tối ưu phản hồi

- Frontend và backend được triển khai thành hai dịch vụ trên Render.
- Backend kết nối Supabase PostgreSQL qua Session Pooler và TLS.
- Biến môi trường được dùng cho database, JWT, OAuth, SMTP, Groq và SePay.
- Caffeine cache danh mục khóa học và bài học để giảm truy vấn lặp.
- HikariCP được cấu hình phù hợp với giới hạn kết nối của Supabase.
- Gói miễn phí có thể tạm ngủ, nên lần truy cập đầu hoặc webhook đôi khi phản hồi chậm.

*(Chèn hình `bao-cao-assets/diagrams/11-so-do-trien-khai.png` vào đây)*

---

## Slide 22 - Kiểm thử và chất lượng

- Nhóm kết hợp kiểm tra API trực tiếp, kiểm tra giao diện trên trình duyệt và đối chiếu mã nguồn/cấu hình.
- Các luồng trọng tâm: xác thực, phân quyền, CRUD khóa học, chương - bài, tiến độ 90%, quiz, chứng chỉ, AI và thanh toán.
- Bảy kiểm tra nhanh API trực tiếp trên backend local đều đạt ở thời điểm lập báo cáo.
- Giao diện được kiểm tra với dữ liệu rỗng, trạng thái loading, lỗi API và các đường dẫn điều hướng chính.
- Các lỗi phát hiện được ghi nhận, sửa lại và kiểm tra lại trước khi chuyển công việc sang Done.

*(Chèn hình `bao-cao-assets/diagrams/13-tong-hop-kiem-thu.png` vào đây)*

---

## Slide 23 - Kết quả đạt được

- Hoàn thành một hệ thống LMS có giao diện, API và cơ sở dữ liệu thật.
- Có luồng đầy đủ từ tạo tài khoản, chọn khóa học, ghi danh, học bài, lưu tiến độ đến kiểm tra và chứng chỉ.
- Có trang quản trị nội dung và người dùng.
- Tích hợp được Google OAuth2, Gmail SMTP, Groq AI và SePay/VietQR.
- Có mã nguồn GitHub, Jira backlog, tài liệu thiết kế, test case, báo cáo và phiên bản triển khai.

*(Chèn ảnh ghép các màn hình: trang chủ, lớp học, dashboard, chatbot và chứng chỉ vào đây)*

---

## Slide 24 - Hạn chế và hướng phát triển

**Hạn chế hiện tại**

- Chưa tách vai trò và dashboard riêng cho Instructor.
- Câu tự luận chưa được chấm tự động; bài kiểm tra cuối khóa còn phụ thuộc một phần vào frontend.
- Chatbot chưa có kho tri thức riêng hoặc cơ chế RAG theo nội dung từng khóa học.
- Kiểm thử tự động và kiểm tra quyền sở hữu dữ liệu chưa bao phủ toàn bộ API.
- Render miễn phí có thời gian khởi động lại và giới hạn tài nguyên.

**Hướng phát triển**

- Chuyển việc chấm bài hoàn toàn về backend và bổ sung ngân hàng câu hỏi lớn hơn.
- Xây dựng chatbot RAG từ bài học, PDF và source code được quản trị.
- Hoàn thiện Instructor, thống kê học tập, thông báo và ứng dụng mobile.
- Bổ sung rate limiting, kiểm thử tự động, giám sát lỗi và hạ tầng luôn hoạt động.

---

## Slide 25 - Kết luận

- CodePath LMS đã đáp ứng các chức năng cốt lõi của một hệ thống quản lý khóa học lập trình trực tuyến.
- Đề tài giúp nhóm em thực hiện đầy đủ các bước từ phân tích yêu cầu, quản lý dự án, thiết kế, lập trình đến kiểm thử và triển khai.
- Sản phẩm hiện tại đủ để sử dụng và trình diễn các luồng chính, đồng thời còn nền tảng rõ ràng để tiếp tục mở rộng.

**XIN CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE**

*(Chèn logo CodePath hoặc ảnh tổng quan sản phẩm vào đây)*
