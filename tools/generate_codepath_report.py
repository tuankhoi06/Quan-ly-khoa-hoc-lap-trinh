from __future__ import annotations

import math
import os
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Ellipse
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "bao-cao-assets"
SCREENSHOTS = ASSETS / "screenshots"
DIAGRAMS = ASSETS / "diagrams"
OUTPUT_DOCX = DOCS / "Bao-cao-do-an-Cong-nghe-phan-mem-CodePath-LMS.docx"

DIAGRAMS.mkdir(parents=True, exist_ok=True)

INSTRUCTOR = "Nguyễn Việt Hưng"
COURSE_SECTION = "CNPM-IT2"
SUBMISSION_DATE = "25/07/2026"
MEMBERS = [
    ("Nguyễn Doãn Huy", "[CẦN CUNG CẤP MSSV]", "Backend Developer"),
    ("Nguyễn Thanh Hồng", "[CẦN CUNG CẤP MSSV]", "PM/BA/Docs"),
    ("Vũ Thị Thu Hướng", "[CẦN CUNG CẤP MSSV]", "Frontend Developer"),
    ("Bùi Quốc Việt", "[CẦN CUNG CẤP MSSV]", "Scrum Master/Jira Manager"),
    ("Đào Nguyên Anh", "[CẦN CUNG CẤP MSSV]", "QA/Tester, Database/DevOps"),
]

NAVY = "#173B57"
TEAL = "#00A884"
GREEN = "#18A873"
BLUE = "#2F6FDD"
AMBER = "#F4A11A"
RED = "#D94B4B"
PURPLE = "#7357D8"
INK = "#161616"
MUTED = "#667085"
TABLE_HEADER = "#343A40"
PALE = "#F4F7FA"
PALE_TEAL = "#E9F8F4"
PALE_BLUE = "#EAF1FD"
PALE_AMBER = "#FFF5DD"
WHITE = "#FFFFFF"
LINE = "#CBD5E1"


def wrap(text: str, width: int = 24) -> str:
    lines = []
    for line in str(text).splitlines() or [""]:
        lines.extend(textwrap.wrap(line, width=width, break_long_words=False) or [""])
    return "\n".join(lines)


def setup_ax(title: str, subtitle: str | None = None, figsize=(13.5, 7.6)):
    fig, ax = plt.subplots(figsize=figsize, dpi=180)
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.text(3, 96, title, fontsize=20, fontweight="bold", color=INK, va="top")
    if subtitle:
        ax.text(3, 90.5, subtitle, fontsize=10.5, color=MUTED, va="top")
    return fig, ax


def box(
    ax,
    x,
    y,
    w,
    h,
    title,
    detail="",
    face=WHITE,
    edge=LINE,
    title_color=INK,
    radius=2.2,
    title_size=11,
    detail_size=8.5,
):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.45,rounding_size={radius}",
        linewidth=1.4,
        edgecolor=edge,
        facecolor=face,
        zorder=2,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h * 0.62,
        wrap(title, max(12, int(w * 1.8))),
        ha="center",
        va="center",
        fontsize=title_size,
        fontweight="bold",
        color=title_color,
        zorder=3,
    )
    if detail:
        ax.text(
            x + w / 2,
            y + h * 0.25,
            wrap(detail, max(15, int(w * 2.1))),
            ha="center",
            va="center",
            fontsize=detail_size,
            color=MUTED,
            zorder=3,
        )
    return patch


def arrow(ax, x1, y1, x2, y2, label="", color=MUTED, bend=0.0, lw=1.5):
    arr = FancyArrowPatch(
        (x1, y1),
        (x2, y2),
        arrowstyle="-|>",
        mutation_scale=13,
        linewidth=lw,
        color=color,
        connectionstyle=f"arc3,rad={bend}",
        zorder=1,
    )
    ax.add_patch(arr)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(
            mx,
            my + (2.2 if abs(x2 - x1) > abs(y2 - y1) else 0),
            label,
            fontsize=8,
            color=color,
            ha="center",
            va="center",
            bbox=dict(facecolor=WHITE, edgecolor="none", pad=1.2),
            zorder=4,
        )
    return arr


def save(fig, name: str):
    path = DIAGRAMS / name
    fig.savefig(path, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)
    return path


def draw_architecture():
    fig, ax = setup_ax(
        "Kiến trúc tổng thể CodePath LMS",
        "Mô hình web ba lớp, tích hợp các dịch vụ ngoài qua API",
    )
    box(ax, 4, 55, 17, 21, "Người dùng", "Học viên\nQuản trị viên", PALE_BLUE, BLUE)
    box(ax, 29, 55, 20, 21, "Frontend ReactJS", "Router • Axios\nGiao diện responsive", PALE_TEAL, TEAL)
    box(ax, 57, 55, 22, 21, "Backend Spring Boot", "REST API • Spring Security\nService • JPA", PALE_AMBER, AMBER)
    box(ax, 84, 55, 13, 21, "Supabase", "PostgreSQL", "#F1EDFF", PURPLE)
    arrow(ax, 21, 65.5, 29, 65.5, "HTTPS")
    arrow(ax, 49, 65.5, 57, 65.5, "JSON/JWT")
    arrow(ax, 79, 65.5, 84, 65.5, "JDBC")

    services = [
        (9, "YouTube", "Video bài học", RED),
        (28, "Groq API", "Trợ lý AI", PURPLE),
        (47, "Google", "OAuth2 • Gmail SMTP", BLUE),
        (66, "SePay", "Webhook thanh toán", GREEN),
        (85, "Render", "Triển khai web", NAVY),
    ]
    for x, title, detail, color in services:
        box(ax, x - 7, 20, 14, 15, title, detail, WHITE, color, title_color=color, title_size=10)
        if title == "YouTube":
            arrow(ax, 36, 55, x, 35, "nhúng video", color, bend=0.08)
        elif title == "Render":
            arrow(ax, 68, 55, x, 35, "deploy", color, bend=-0.08)
        else:
            arrow(ax, 68, 55, x, 35, "API", color, bend=(x - 50) / 280)
    ax.text(
        3,
        6,
        "Nguyên tắc: frontend không truy cập trực tiếp cơ sở dữ liệu; khóa bí mật được giữ ở backend; "
        "các API quản trị được bảo vệ theo vai trò.",
        fontsize=9.5,
        color=MUTED,
    )
    return save(fig, "01-kien-truc-tong-the.png")


def draw_use_case():
    fig, ax = setup_ax(
        "Biểu đồ ca sử dụng tổng quát",
        "Ký pháp UML: tác nhân nằm ngoài biên hệ thống; đường liên kết không có mũi tên",
        figsize=(14.5, 9.5),
    )
    boundary = FancyBboxPatch(
        (18, 5.5),
        64,
        82.5,
        boxstyle="square,pad=0",
        linewidth=1.4,
        edgecolor=INK,
        facecolor="#FCFCFC",
        zorder=0,
    )
    ax.add_patch(boundary)
    ax.text(20, 85, "HỆ THỐNG CODEPATH LMS", fontsize=9.5, fontweight="bold", color=INK)

    def use_case(x, y, label, width=23.5):
        ellipse = Ellipse((x, y), width, 6.2, facecolor=WHITE, edgecolor=INK, lw=1.05, zorder=2)
        ax.add_patch(ellipse)
        ax.text(x, y, wrap(label, 25), ha="center", va="center", fontsize=7.5, color=INK, zorder=3)
        return width / 2

    shared_cases = [
        (50, 79, "Đăng nhập"),
        (50, 70, "Khôi phục mật khẩu"),
    ]
    learner_cases = [
        (34, 61, "Đăng ký và xác thực email"),
        (34, 54, "Xem danh sách và chi tiết khóa học"),
        (34, 47, "Thanh toán và ghi danh"),
        (34, 40, "Học bài và lưu tiến độ"),
        (34, 33, "Làm bài kiểm tra cuối khóa"),
        (34, 26, "Tải chứng chỉ"),
        (34, 19, "Hỏi chatbot AI"),
        (34, 10, "Thảo luận và gửi phản hồi"),
    ]
    admin_cases = [
        (66, 61, "Quản lý người dùng"),
        (66, 48.5, "Quản lý khóa học"),
        (66, 36, "Quản lý bài học theo chương"),
        (66, 23.5, "Quản lý câu hỏi cuối khóa"),
        (66, 11, "Theo dõi dữ liệu học tập"),
    ]

    for index, (x, y, label) in enumerate(shared_cases):
        half_width = use_case(x, y, label)
        left_corridor = 15.5 + index * 0.8
        right_corridor = 84.5 - index * 0.8
        ax.plot([12, left_corridor, left_corridor, x - half_width], [52, 52, y, y], color=INK, lw=0.85, zorder=1)
        ax.plot([88, right_corridor, right_corridor, x + half_width], [52, 52, y, y], color=INK, lw=0.85, zorder=1)
    for x, y, label in learner_cases:
        half_width = use_case(x, y, label)
        ax.plot([12, x - half_width], [52, y], color=INK, lw=0.85, zorder=1)
    for x, y, label in admin_cases:
        half_width = use_case(x, y, label)
        ax.plot([88, x + half_width], [52, y], color=INK, lw=0.85, zorder=1)

    for x, label in [(8, "Học viên"), (92, "Quản trị viên")]:
        ax.add_patch(plt.Circle((x, 59), 2.2, fill=False, color=INK, lw=1.4))
        ax.plot([x, x], [56.8, 49], color=INK, lw=1.4)
        ax.plot([x - 4, x + 4], [54.5, 54.5], color=INK, lw=1.4)
        ax.plot([x, x - 3], [49, 44], color=INK, lw=1.4)
        ax.plot([x, x + 3], [49, 44], color=INK, lw=1.4)
        ax.text(x, 39.5, label, fontsize=9, fontweight="bold", ha="center", color=INK)
    ax.text(
        50,
        2.2,
        "Các chức năng chi tiết được mô tả trong bảng đặc tả ca sử dụng và các biểu đồ hành vi.",
        fontsize=8.2,
        color=MUTED,
        ha="center",
    )
    return save(fig, "02-use-case-tong-quat.png")


def draw_learning_activity():
    fig, ax = setup_ax(
        "Biểu đồ hoạt động: quy trình học một khóa học",
        "Ký pháp UML Activity Diagram: nút bắt đầu, hành động, quyết định, nhánh điều kiện và nút kết thúc",
        figsize=(14.5, 9.2),
    )
    ax.add_patch(plt.Circle((50, 87), 1.55, facecolor=INK, edgecolor=INK, zorder=3))

    def action(x, y, title, w=26, h=6.8):
        patch = FancyBboxPatch(
            (x - w / 2, y - 4),
            w,
            h,
            boxstyle="round,pad=0.3,rounding_size=1.2",
            linewidth=1.15,
            edgecolor=INK,
            facecolor=WHITE,
            zorder=2,
        )
        ax.add_patch(patch)
        ax.text(x, y - 0.6, wrap(title, 29), fontsize=8.2, ha="center", va="center", color=INK, zorder=3)
        return w, h

    action(50, 80, "Đăng nhập", 23)
    action(50, 71, "Chọn khóa học đã ghi danh", 27)
    action(50, 62, "Chọn chương và bài học", 27)
    action(50, 53, "Xem video YouTube và gửi mốc phát", 31)
    action(22, 35, "Lưu mốc xem lớn nhất", 24)
    action(74, 43.5, "Đánh dấu bài học hoàn thành", 25)
    action(70, 34, "Trả lời câu hỏi ôn tập và câu tự luận", 29)
    action(43, 12.5, "Chọn bài học tiếp theo", 25)
    action(89, 22.5, "Làm và nộp bài kiểm tra cuối khóa", 20)
    action(89, 12.5, "Xem và tải chứng chỉ", 20)

    watch_decision = plt.Polygon(
        [[50, 48.5], [60, 43.5], [50, 38.5], [40, 43.5]],
        closed=True,
        facecolor=WHITE,
        edgecolor=INK,
        linewidth=1.2,
        zorder=2,
    )
    ax.add_patch(watch_decision)
    ax.text(50, 43.5, "Đã xem ≥ 90%?", fontsize=8.3, ha="center", va="center", color=INK, zorder=3)

    course_decision = plt.Polygon(
        [[70, 29], [80, 22.5], [70, 16], [60, 22.5]],
        closed=True,
        facecolor=WHITE,
        edgecolor=INK,
        linewidth=1.2,
        zorder=2,
    )
    ax.add_patch(course_decision)
    ax.text(70, 22.5, "Đã hoàn thành\ntất cả bài học?", fontsize=7.8, ha="center", va="center", color=INK, zorder=3)

    arrow(ax, 50, 85.4, 50, 83.5, color=INK)
    for y1, y2 in [(76, 74.5), (67, 65.5), (58, 56.5), (49, 48.5)]:
        arrow(ax, 50, y1, 50, y2, color=INK)
    arrow(ax, 40, 43.5, 34, 35, "[Chưa đạt]", color=INK)
    arrow(ax, 60, 43.5, 61.5, 43.5, "[Đạt]", color=INK)
    arrow(ax, 74, 39.5, 70, 37.4, color=INK)
    arrow(ax, 70, 30, 70, 29, color=INK)
    arrow(ax, 60, 22.5, 55.5, 12.5, "[Chưa]", color=INK)
    arrow(ax, 80, 22.5, 79, 22.5, "[Đã]", color=INK)
    arrow(ax, 89, 18.5, 89, 15.9, color=INK)

    # Vòng lặp xem tiếp video khi chưa đạt 90%.
    arrow(ax, 22, 39, 34.5, 53, "Tiếp tục xem", color=INK, bend=0.2)

    # Vòng lặp trở lại bước chọn bài khi khóa học vẫn còn bài chưa hoàn thành.
    ax.plot([30.5, 5, 5], [12.5, 12.5, 62], color=INK, lw=1.2, zorder=1)
    arrow(ax, 5, 62, 36.5, 62, color=INK)

    ax.add_patch(plt.Circle((89, 5.2), 1.8, facecolor=WHITE, edgecolor=INK, linewidth=1.2, zorder=3))
    ax.add_patch(plt.Circle((89, 5.2), 1.0, facecolor=INK, edgecolor=INK, zorder=3))
    arrow(ax, 89, 8.5, 89, 7.2, color=INK)
    return save(fig, "03-hoat-dong-hoc-tap.png")


def sequence_diagram(filename: str, title: str, subtitle: str, actors, messages):
    fig, ax = setup_ax(title, subtitle, figsize=(14, 8))
    xs = [10 + i * (80 / max(1, len(actors) - 1)) for i in range(len(actors))]
    spacing = 80 / max(1, len(actors) - 1)
    participant_width = min(14, max(9.5, spacing - 2.0))
    participant_title_size = 7.5 if len(actors) > 6 else 9
    for x, actor in zip(xs, actors):
        box(
            ax,
            x - participant_width / 2,
            78,
            participant_width,
            9,
            actor,
            "",
            WHITE,
            INK,
            radius=0.5,
            title_size=participant_title_size,
        )
        ax.plot([x, x], [12, 78], color=INK, lw=0.9, linestyle=(0, (4, 3)))
    start_y = 71
    step = min(7.6, 63 / max(1, len(messages)))
    message_size = min(7.6, max(5.2, step * 1.4))
    for i, (src, dst, label, response) in enumerate(messages):
        y = start_y - i * step
        x1, x2 = xs[src], xs[dst]
        style_color = MUTED if response else INK
        arr = FancyArrowPatch(
            (x1, y),
            (x2, y),
            arrowstyle="->",
            mutation_scale=12,
            linewidth=1.1,
            linestyle="--" if response else "-",
            color=style_color,
            zorder=3,
        )
        ax.add_patch(arr)
        ax.text(
            (x1 + x2) / 2,
            y + 1.1,
            f"{i + 1}. {label}",
            fontsize=message_size,
            color=INK,
            ha="center",
            va="bottom",
            bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.8),
            zorder=4,
        )
    ax.text(
        3,
        5,
        "Đường liền thể hiện lời gọi; đường nét đứt thể hiện dữ liệu trả về.",
        fontsize=8.8,
        color=MUTED,
    )
    return save(fig, filename)


def draw_sequences():
    paths = []
    paths.append(
        sequence_diagram(
            "04-tuan-tu-dang-nhap-jwt.png",
            "Biểu đồ tuần tự: đăng nhập và cấp JWT",
            "Luồng xác thực email/mật khẩu trong phiên bản hiện tại",
            [
                "Học viên",
                "React",
                "AuthController",
                "Authentication\nManager",
                "CustomUserDetails\nService",
                "User\nRepository",
                "JwtUtils",
            ],
            [
                (0, 1, "Nhập email, mật khẩu", False),
                (1, 2, "POST /api/auth/login", False),
                (2, 3, "authenticate(loginRequest)", False),
                (3, 4, "loadUserByUsername(email)", False),
                (4, 5, "findByEmail(email)", False),
                (5, 4, "Trả User", True),
                (4, 3, "Trả UserDetails/UserPrincipal", True),
                (3, 2, "Authentication thành công; đã kiểm tra BCrypt", True),
                (2, 6, "generateJwtToken(authentication)", False),
                (6, 2, "Trả JWT có role và hạn dùng", True),
                (2, 1, "200 OK + JwtResponseDTO", True),
                (1, 0, "Điều hướng theo vai trò", True),
            ],
        )
    )
    paths.append(
        sequence_diagram(
            "05-tuan-tu-tien-do-90.png",
            "Biểu đồ tuần tự: cập nhật tiến độ bài học",
            "Backend tính trạng thái hoàn thành từ playedTime và duration",
            [
                "YouTube Player",
                "React",
                "LessonProgress\nController",
                "LessonProgress\nService",
                "LessonProgress\nRepository",
                "PostgreSQL",
            ],
            [
                (0, 1, "Phát video và gửi playedTime/duration", False),
                (1, 2, "PUT /api/lesson-progress/update", False),
                (2, 3, "updateProgress(request)", False),
                (3, 4, "Tìm tiến độ theo userId/lessonId", False),
                (4, 5, "SELECT LessonProgress", False),
                (5, 4, "Progress hiện tại hoặc rỗng", True),
                (4, 3, "Trả dữ liệu tiến độ", True),
                (3, 3, "max(old, playedTime); tính phần trăm", False),
                (3, 4, "save(progress), completed nếu ≥ 90%", False),
                (4, 5, "INSERT/UPDATE LessonProgress", False),
                (5, 4, "Bản ghi đã lưu", True),
                (4, 3, "Trả LessonProgress đã lưu", True),
                (3, 2, "Trả LessonProgressResponse", True),
                (2, 1, "200 OK + tiến độ bài học", True),
            ],
        )
    )
    paths.append(
        sequence_diagram(
            "06-tuan-tu-chatbot-ai.png",
            "Biểu đồ tuần tự: hỏi đáp với chatbot AI",
            "System prompt giới hạn chủ đề trước khi gửi câu hỏi tới Groq",
            [
                "Học viên",
                "ChatWidget",
                "AiChat\nController",
                "AiChat\nService",
                "Groq API",
            ],
            [
                (0, 1, "Nhập câu hỏi", False),
                (1, 2, "POST /api/ai-chat", False),
                (2, 3, "ask(request)", False),
                (3, 3, "Kiểm tra message và giới hạn 2.500 ký tự", False),
                (3, 3, "Lọc tối đa 8 lượt; gắn system prompt giới hạn chủ đề", False),
                (3, 4, "POST chat/completions + model + messages", False),
                (4, 3, "Trả nội dung câu trả lời", True),
                (3, 3, "Chuẩn hóa kết quả và lỗi/timeout", False),
                (3, 2, "Trả AiChatResponse", True),
                (2, 1, "200 OK + nội dung hỗ trợ", True),
                (1, 0, "Hiển thị hội thoại", True),
            ],
        )
    )
    paths.append(
        sequence_diagram(
            "07-tuan-tu-thanh-toan-sepay.png",
            "Biểu đồ tuần tự: thanh toán và ghi danh",
            "SePay webhook xác nhận giao dịch trước khi tạo Learning",
            [
                "Học viên",
                "React",
                "Payment\nController",
                "Payment\nService",
                "CoursePayment\nRepository",
                "SePay",
                "Learning\nService",
                "PostgreSQL",
            ],
            [
                (0, 1, "Chọn thanh toán khóa học", False),
                (1, 2, "POST /api/payments/course", False),
                (2, 3, "createCoursePayment(userId, courseId)", False),
                (3, 4, "Kiểm tra và tạo CoursePayment PENDING", False),
                (4, 7, "SELECT/INSERT course_payments", False),
                (7, 4, "Payment đã lưu", True),
                (4, 3, "Trả mã thanh toán", True),
                (3, 2, "200 OK + QR + mã LMS", True),
                (1, 0, "Hiển thị VietQR", True),
                (0, 5, "Chuyển khoản đúng nội dung", False),
                (5, 2, "POST /api/payments/sepay-webhook", False),
                (2, 3, "confirmSepayPayment(payload, API key)", False),
                (3, 3, "Kiểm tra API key, mã, số tiền", False),
                (3, 4, "Tìm payment và lưu trạng thái PAID", False),
                (4, 7, "UPDATE course_payments", False),
                (3, 6, "enrollCourse(user, course)", False),
                (6, 7, "INSERT Progress và Learning", False),
                (7, 6, "Ghi danh thành công", True),
                (2, 5, "200 OK + success=true", True),
                (1, 2, "GET /api/payments/{paymentId} (polling)", False),
                (2, 1, "200 OK + trạng thái PAID", True),
                (1, 0, "Mở khóa khóa học", True),
            ],
        )
    )
    return paths


def draw_erd():
    fig, ax = setup_ax(
        "Mô hình dữ liệu quan hệ cốt lõi",
        "PK: khóa chính • FK: khóa ngoại • UQ: ràng buộc duy nhất",
        figsize=(15, 9.5),
    )

    def entity(x, y, w, h, name, fields):
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                w,
                h,
                boxstyle="square,pad=0",
                linewidth=1.1,
                edgecolor=INK,
                facecolor=WHITE,
                zorder=2,
            )
        )
        ax.add_patch(
            FancyBboxPatch(
                (x, y + h - 5),
                w,
                5,
                boxstyle="square,pad=0",
                linewidth=0,
                facecolor="#E9ECEF",
                zorder=2.2,
            )
        )
        ax.plot([x, x + w], [y + h - 5, y + h - 5], color=INK, lw=1, zorder=3)
        ax.text(x + w / 2, y + h - 2.5, name, fontsize=8.8, fontweight="bold", ha="center", va="center", color=INK, zorder=3)
        ax.text(x + 0.9, y + h - 6.3, "\n".join(fields), fontsize=6.8, ha="left", va="top", color=INK, linespacing=1.2, zorder=3)

    entity(2, 38, 22, 24, "USERS", ["PK id", "UQ email", "username", "password", "role, is_active", "created_at, updated_at"])
    entity(76, 38, 22, 24, "COURSE", ["PK course_id", "course_name", "price, instructor", "category, level", "duration_hours", "description"])
    entity(39, 73, 22, 15, "LEARNING", ["PK id", "FK user_id", "FK course_id"])
    entity(39, 55, 22, 15, "ASSESSMENT", ["PK id", "FK user_id", "FK course_id", "marks"])
    entity(39, 37, 22, 15, "COURSE_PAYMENTS", ["PK id", "UQ payment_code", "UQ sepay_transaction_id", "FK user_id, course_id", "amount, status"])
    entity(69, 10, 29, 18, "COURSE_LESSONS", ["PK lesson_id", "FK course_id", "chapter_title, chapter_order", "title, lesson_order", "video_url, material_url"])
    entity(39, 10, 22, 18, "QUESTIONS", ["PK id", "FK course_id", "question, option1..4", "answer"])
    entity(2, 10, 26, 18, "LESSON_PROGRESS", ["PK id", "FK user_id, lesson_id", "UQ (user_id, lesson_id)", "played_time, duration", "completed, review_passed"])

    def relation(points, labels):
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=INK, lw=0.9, zorder=1)
        for x, y, value in labels:
            ax.text(
                x,
                y,
                value,
                fontsize=7,
                color=INK,
                ha="center",
                va="center",
                bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.25),
                zorder=4,
            )

    relation([(24, 57), (32, 57), (32, 80.5), (39, 80.5)], [(25.0, 58.2, "1"), (37.0, 81.7, "0..*")])
    relation([(24, 51), (39, 62.5)], [(25.0, 52.0, "1"), (37.0, 63.8, "0..*")])
    relation([(24, 45), (32, 45), (32, 44.5), (39, 44.5)], [(25.0, 46.2, "1"), (37.0, 45.8, "0..*")])
    relation([(76, 57), (68, 57), (68, 80.5), (61, 80.5)], [(75.0, 58.2, "1"), (63.0, 81.7, "0..*")])
    relation([(76, 51), (61, 62.5)], [(75.0, 52.0, "1"), (63.0, 63.8, "0..*")])
    relation([(76, 45), (68, 45), (68, 44.5), (61, 44.5)], [(75.0, 46.2, "1"), (63.0, 45.8, "0..*")])
    relation([(13, 38), (13, 28)], [(14.3, 36.8, "1"), (14.8, 29.2, "0..*")])
    relation([(87, 38), (87, 28)], [(88.3, 36.8, "1"), (89.0, 29.2, "0..*")])
    relation([(76, 42), (66, 42), (66, 19), (61, 19)], [(75.0, 40.8, "1"), (63.0, 20.2, "0..*")])
    relation([(69, 15), (65, 15), (65, 5), (15, 5), (15, 10)], [(67.5, 16.2, "1"), (16.8, 8.7, "0..*")])

    return save(fig, "08-erd-co-so-du-lieu.png")


def draw_components():
    fig, ax = setup_ax(
        "Sơ đồ thành phần backend",
        "Các lớp được tổ chức theo trách nhiệm để giảm phụ thuộc trực tiếp",
    )
    layers = [
        (79, "CONTROLLER", "Auth • Course • Lesson • Progress • Assessment • Payment • AI", PALE_BLUE, BLUE),
        (61, "SERVICE", "Nghiệp vụ, kiểm tra quyền, giao dịch, tích hợp dịch vụ ngoài", PALE_TEAL, TEAL),
        (43, "REPOSITORY", "Spring Data JPA • truy vấn dữ liệu • cache danh mục", PALE_AMBER, AMBER),
        (25, "ENTITY / DTO", "Ánh xạ bảng PostgreSQL • hợp đồng dữ liệu JSON", "#F1EDFF", PURPLE),
        (7, "INFRASTRUCTURE", "Spring Security • JWT • Caffeine • SMTP • HTTP client", PALE, NAVY),
    ]
    for y, name, detail, face, edge in layers:
        box(ax, 15, y, 70, 12, name, detail, face, edge, title_size=11, detail_size=8.4)
    for y1, y2 in [(79, 73), (61, 55), (43, 37), (25, 19)]:
        arrow(ax, 50, y1, 50, y2, "gọi")
    ax.text(6, 88, "REST / JSON", fontsize=9, color=BLUE, fontweight="bold")
    ax.text(86, 88, "PostgreSQL", fontsize=9, color=PURPLE, fontweight="bold")
    return save(fig, "09-so-do-thanh-phan.png")


def draw_class_diagram():
    fig, ax = setup_ax(
        "Biểu đồ lớp miền nghiệp vụ",
        "Các entity chính và quan hệ ánh xạ trong backend Spring Boot/JPA",
        figsize=(15, 9.2),
    )

    def uml_class(x, y, w, h, name, attributes):
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                w,
                h,
                boxstyle="square,pad=0",
                linewidth=1.15,
                edgecolor=INK,
                facecolor=WHITE,
                zorder=2,
            )
        )
        name_h = 5.2
        ax.add_patch(
            FancyBboxPatch(
                (x, y + h - name_h),
                w,
                name_h,
                boxstyle="square,pad=0",
                linewidth=0,
                facecolor="#E9ECEF",
                zorder=2.2,
            )
        )
        ax.plot([x, x + w], [y + h - name_h, y + h - name_h], color=INK, lw=1, zorder=3)
        ax.text(x + w / 2, y + h - name_h / 2, name, ha="center", va="center", fontsize=9.1, fontweight="bold", color=INK, zorder=3)
        ax.text(
            x + 1.0,
            y + h - name_h - 1.4,
            "\n".join(f"- {item}" for item in attributes),
            ha="left",
            va="top",
            fontsize=6.7,
            color=INK,
            linespacing=1.25,
            zorder=3,
        )
    uml_class(2, 60, 27, 27, "User", [
        "id: UUID",
        "username: String",
        "email: String",
        "password: String",
        "role: UserRole",
        "isActive: Boolean",
    ])
    uml_class(38, 74, 24, 14, "Learning", [
        "id: UUID",
        "user: User",
        "course: Course",
    ])
    uml_class(73, 60, 25, 27, "Course", [
        "course_id: UUID",
        "course_name: String",
        "price: int",
        "instructor: String",
        "category, level: String",
        "durationHours: Integer",
    ])
    uml_class(2, 30, 30, 25, "LessonProgress", [
        "id: UUID",
        "user: User",
        "lesson: CourseLesson",
        "playedTime, duration: float",
        "completed: boolean",
        "reviewPassed: Boolean",
    ])
    uml_class(36, 30, 30, 25, "CourseLesson", [
        "lessonId: UUID",
        "course: Course",
        "title, description: String",
        "chapterTitle, chapterOrder",
        "videoUrl: String",
        "lessonOrder: Integer",
    ])
    uml_class(70, 34, 28, 21, "Questions", [
        "id: UUID",
        "course: Course",
        "question: String",
        "option1..4: String",
        "answer: String",
    ])
    uml_class(2, 3, 30, 22, "Assessment", [
        "id: UUID",
        "user: User",
        "course: Course",
        "marks: int",
    ])
    uml_class(70, 3, 28, 25, "CoursePayment", [
        "id: UUID",
        "paymentCode: String",
        "user: User",
        "course: Course",
        "amount: int",
        "status: PaymentStatus",
    ])

    def relation(points, labels):
        xs, ys = zip(*points)
        ax.plot(xs, ys, color=INK, lw=1.0, zorder=1)
        for x, y, value in labels:
            ax.text(
                x,
                y,
                value,
                fontsize=7.0,
                color=INK,
                bbox=dict(facecolor=WHITE, edgecolor="none", pad=0.35),
                zorder=4,
            )

    # User - Learning - Course: quan hệ ghi danh nhiều-nhiều thông qua Learning.
    relation([(29, 74), (38, 80)], [(29.3, 75.4, "1"), (35.3, 77.0, "0..*")])
    relation([(62, 80), (73, 74)], [(62.3, 77.2, "0..*"), (70.0, 75.2, "1")])

    # Nội dung khóa học và tiến độ theo từng bài.
    relation([(85, 60), (58, 55)], [(83.5, 59.0, "1"), (59.5, 56.0, "0..*")])
    relation([(85, 60), (85, 55)], [(86.0, 57.0, "1"), (86.0, 55.3, "0..*")])
    relation([(32, 42.5), (36, 42.5)], [(28.8, 43.8, "0..*"), (36.4, 43.8, "1")])
    relation([(15, 60), (15, 55)], [(16.0, 57.4, "1"), (16.0, 55.4, "0..*")])

    # Kết quả assessment và thanh toán gắn với User/Course.
    relation([(2, 66), (0.5, 66), (0.5, 25), (2, 25)], [(0.8, 46.0, "1"), (2.5, 25.5, "0..*")])
    relation([(98, 66), (99.5, 66), (99.5, 28), (98, 28)], [(96.7, 65.0, "1"), (96.4, 27.0, "0..*")])

    ax.text(
        3,
        1.0,
        "Assessment và CoursePayment thể hiện trực tiếp user/course qua thuộc tính; Controller, Service, Repository và DTO thuộc sơ đồ kiến trúc thành phần.",
        fontsize=8.2,
        color=MUTED,
    )
    return save(fig, "10-bieu-do-lop-mien.png")


def draw_deployment():
    fig, ax = setup_ax(
        "Sơ đồ triển khai",
        "Môi trường cục bộ phục vụ phát triển; Render và Supabase phục vụ triển khai trực tuyến",
    )
    box(ax, 4, 52, 18, 25, "Thiết bị người dùng", "Edge/Chrome\nHTTPS", PALE_BLUE, BLUE)
    box(ax, 30, 52, 24, 25, "Render Frontend", "React build\nSPA static service", PALE_TEAL, TEAL)
    box(ax, 62, 52, 24, 25, "Render Backend", "Spring Boot container\nREST API", PALE_AMBER, AMBER)
    box(ax, 62, 16, 24, 20, "Supabase Cloud", "PostgreSQL\nSession Pooler", "#F1EDFF", PURPLE)
    box(ax, 4, 16, 50, 20, "Dịch vụ tích hợp", "YouTube • Groq • Google OAuth/Gmail • SePay webhook", WHITE, NAVY)
    arrow(ax, 22, 64, 30, 64, "HTTPS")
    arrow(ax, 54, 64, 62, 64, "HTTPS/JSON")
    arrow(ax, 74, 52, 74, 36, "JDBC/TLS")
    arrow(ax, 62, 29, 54, 26, "HTTPS API")
    ax.text(
        3,
        7,
        "Lưu ý vận hành: gói miễn phí có thể tạm ngủ và mất thời gian khởi động lại; backend dùng pool kết nối và bộ nhớ đệm để giảm thời gian chờ.",
        fontsize=9,
        color=MUTED,
    )
    return save(fig, "11-so-do-trien-khai.png")


def draw_timeline():
    fig, ax = plt.subplots(figsize=(13.5, 6.8), dpi=180)
    fig.patch.set_facecolor(WHITE)
    phases = [
        ("Khảo sát & Product Vision", 0, 2, BLUE),
        ("Phân tích yêu cầu & backlog", 1, 3, TEAL),
        ("Xác thực & nền tảng", 2, 3, PURPLE),
        ("Quản lý khóa học", 4, 3, GREEN),
        ("Học tập & tiến độ", 6, 3, AMBER),
        ("Quiz, AI, thanh toán", 8, 3, RED),
        ("Kiểm thử, sửa lỗi, tài liệu", 10, 3, NAVY),
    ]
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.8, len(phases) - 0.2)
    for i, (name, start, duration, color) in enumerate(reversed(phases)):
        ax.barh(i, duration, left=start, height=0.55, color=color, alpha=0.9)
        ax.text(start + 0.15, i, name, va="center", ha="left", color=WHITE, fontsize=9, fontweight="bold")
    ax.set_yticks([])
    ax.set_xticks(range(0, 13))
    ax.set_xticklabels([f"T{i + 1}" for i in range(13)], fontsize=8)
    ax.grid(axis="x", linestyle="--", color=LINE, alpha=0.8)
    ax.set_title("Kế hoạch triển khai theo các chu kỳ ngắn", fontsize=18, fontweight="bold", loc="left", color=INK, pad=20)
    ax.set_xlabel("Mốc tuần tương đối của dự án (dùng để theo dõi, không phải thời lượng khóa học)", color=MUTED)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.tight_layout()
    return save(fig, "12-ke-hoach-trien-khai.png")


def draw_test_chart():
    labels = ["API", "Trang công khai", "Quản trị", "Học tập", "Quiz", "Hồ sơ", "Chatbot"]
    values = [7, 3, 2, 2, 2, 1, 1]
    colors = [BLUE, TEAL, AMBER, GREEN, PURPLE, NAVY, RED]
    fig, ax = plt.subplots(figsize=(12.5, 6.3), dpi=180)
    fig.patch.set_facecolor(WHITE)
    bars = ax.bar(labels, values, color=colors, width=0.62)
    ax.set_ylim(0, 8)
    ax.set_ylabel("Số kiểm tra đã đối chiếu")
    ax.set_title("Tổng hợp phạm vi kiểm tra bản báo cáo", fontsize=18, fontweight="bold", loc="left", color=INK, pad=16)
    ax.grid(axis="y", linestyle="--", color=LINE, alpha=0.7)
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 0.15, str(val), ha="center", fontsize=10, fontweight="bold")
    ax.text(
        0,
        -1.2,
        "7 phép kiểm tra nhanh API chạy trực tiếp trên backend cục bộ đều đạt; các nhóm còn lại được kiểm tra qua giao diện và mã nguồn.",
        transform=ax.transData,
        fontsize=9,
        color=MUTED,
    )
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="x", labelsize=9)
    fig.tight_layout()
    return save(fig, "13-tong-hop-kiem-thu.png")


def generate_diagrams():
    paths = {
        "architecture": draw_architecture(),
        "use_case": draw_use_case(),
        "activity": draw_learning_activity(),
        "erd": draw_erd(),
        "components": draw_components(),
        "class_diagram": draw_class_diagram(),
        "deployment": draw_deployment(),
        "timeline": draw_timeline(),
        "test_chart": draw_test_chart(),
    }
    seq = draw_sequences()
    paths.update(
        {
            "seq_login": seq[0],
            "seq_progress": seq[1],
            "seq_ai": seq[2],
            "seq_payment": seq[3],
        }
    )
    return paths


def set_cell_shading(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill.replace("#", ""))


def set_cell_margins(cell, top=80, start=90, bottom=80, end=90):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_keep_with_next(paragraph, value=True):
    p_pr = paragraph._p.get_or_add_pPr()
    keep = p_pr.find(qn("w:keepNext"))
    if keep is None:
        keep = OxmlElement("w:keepNext")
        p_pr.append(keep)
    keep.set(qn("w:val"), "1" if value else "0")


def set_repeat_heading(paragraph):
    set_keep_with_next(paragraph, True)
    p_pr = paragraph._p.get_or_add_pPr()
    keep_lines = OxmlElement("w:keepLines")
    keep_lines.set(qn("w:val"), "1")
    p_pr.append(keep_lines)


def set_font(run, name="Times New Roman", size=13, bold=None, color=None, italic=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color.replace("#", ""))


def add_field(paragraph, instruction: str, placeholder: str = ""):
    run = paragraph.add_run()
    fld_char = OxmlElement("w:fldChar")
    fld_char.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = instruction
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = placeholder
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend([fld_char, instr_text, sep, text, end])
    return run


class ReportBuilder:
    def __init__(self, diagrams):
        self.doc = Document()
        self.diagrams = diagrams
        self.fig_no = 0
        self.table_no = 0
        self._setup()

    def _setup(self):
        section = self.doc.sections[0]
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)
        section.header_distance = Cm(0.8)
        section.footer_distance = Cm(0.9)
        section.different_first_page_header_footer = True

        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = "Times New Roman"
        normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        normal.font.size = Pt(13)
        normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        normal.paragraph_format.line_spacing = 1.3
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.first_line_indent = Cm(1)

        heading_specs = {
            "Title": (22, INK, True, WD_ALIGN_PARAGRAPH.LEFT),
            "Heading 1": (17, INK, True, WD_ALIGN_PARAGRAPH.LEFT),
            "Heading 2": (15, INK, True, WD_ALIGN_PARAGRAPH.LEFT),
            "Heading 3": (13, INK, True, WD_ALIGN_PARAGRAPH.LEFT),
            "Caption": (11, MUTED, False, WD_ALIGN_PARAGRAPH.CENTER),
        }
        for style_name, (size, color, bold, align) in heading_specs.items():
            style = styles[style_name]
            style.font.name = "Times New Roman"
            style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
            style.font.size = Pt(size)
            style.font.bold = bold
            style.font.color.rgb = RGBColor.from_string(color.replace("#", ""))
            style.paragraph_format.alignment = align
            style.paragraph_format.space_before = Pt(10)
            style.paragraph_format.space_after = Pt(6)
            style.paragraph_format.keep_with_next = True

        if "Report Bullet" not in styles:
            bullet = styles.add_style("Report Bullet", WD_STYLE_TYPE.PARAGRAPH)
            bullet.base_style = styles["Normal"]
            bullet.paragraph_format.left_indent = Cm(0.8)
            bullet.paragraph_format.first_line_indent = Cm(-0.45)
            bullet.paragraph_format.space_after = Pt(3)
        if "Report Note" not in styles:
            note = styles.add_style("Report Note", WD_STYLE_TYPE.PARAGRAPH)
            note.base_style = styles["Normal"]
            note.font.name = "Times New Roman"
            note._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
            note.font.size = Pt(11.5)
            note.font.italic = True
            note.font.color.rgb = RGBColor.from_string(MUTED.replace("#", ""))
            note.paragraph_format.left_indent = Cm(0.8)
            note.paragraph_format.right_indent = Cm(0.8)
            note.paragraph_format.first_line_indent = Cm(0)

        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        hr = hp.add_run("BÁO CÁO ĐỒ ÁN CÔNG NGHỆ PHẦN MỀM – CODEPATH LMS")
        set_font(hr, "Times New Roman", 9, True, INK)

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fr = fp.add_run("Trang ")
        set_font(fr, "Times New Roman", 10, False, MUTED)
        add_field(fp, "PAGE", "1")
        fr2 = fp.add_run(" / ")
        set_font(fr2, "Times New Roman", 10, False, MUTED)
        add_field(fp, "NUMPAGES", "1")

        first_header = section.first_page_header
        first_header.paragraphs[0].clear()
        first_footer = section.first_page_footer
        first_footer.paragraphs[0].clear()

        settings = self.doc.settings._element
        update_fields = OxmlElement("w:updateFields")
        update_fields.set(qn("w:val"), "true")
        settings.append(update_fields)

        core = self.doc.core_properties
        core.title = "Báo cáo đồ án Công nghệ phần mềm - CodePath LMS"
        core.subject = "Website quản lý khóa học lập trình"
        core.author = "Nhóm 2"
        core.keywords = "CodePath LMS, Spring Boot, ReactJS, Supabase, Scrum"
        core.comments = "Bản dự thảo đầy đủ phục vụ giảng viên góp ý trước khi nộp."

    def paragraph(
        self,
        text="",
        *,
        align=None,
        bold=False,
        italic=False,
        size=None,
        color=None,
        first_indent=True,
        style=None,
        keep=False,
    ):
        p = self.doc.add_paragraph(style=style)
        if align is not None:
            p.alignment = align
        if not first_indent:
            p.paragraph_format.first_line_indent = Cm(0)
        r = p.add_run(text)
        set_font(r, size=size or 13, bold=bold, italic=italic, color=color)
        if keep:
            set_keep_with_next(p)
        return p

    def rich_paragraph(self, parts, *, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=True):
        p = self.doc.add_paragraph()
        p.alignment = align
        if not first_indent:
            p.paragraph_format.first_line_indent = Cm(0)
        for item in parts:
            if isinstance(item, str):
                text, bold, italic, color = item, False, False, None
            else:
                text = item.get("text", "")
                bold = item.get("bold", False)
                italic = item.get("italic", False)
                color = item.get("color")
            run = p.add_run(text)
            set_font(run, size=13, bold=bold, italic=italic, color=color)
        return p

    def bullet(self, text, level=0):
        p = self.doc.add_paragraph(style="Report Bullet")
        p.paragraph_format.left_indent = Cm(0.8 + level * 0.7)
        p.paragraph_format.first_line_indent = Cm(-0.45)
        r = p.add_run("• " + text)
        set_font(r, size=13)
        return p

    def numbered(self, text, number):
        return self.bullet(f"{number}. {text}")

    def heading(self, text, level=1):
        p = self.doc.add_heading(text, level=level)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(0)
        p.paragraph_format.right_indent = Cm(0)
        p.paragraph_format.first_line_indent = Cm(0)
        for run in p.runs:
            set_font(run, "Times New Roman", 17 if level == 1 else 15 if level == 2 else 13, True, INK)
        set_repeat_heading(p)
        return p

    def chapter(self, number, title):
        self.doc.add_page_break()
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(10)
        r1 = p.add_run(f"CHƯƠNG {number}\n")
        set_font(r1, size=17, bold=True, color=INK)
        r2 = p.add_run(title.upper())
        set_font(r2, size=18, bold=True, color=INK)
        return p

    def table(self, headers, rows, widths=None, font_size=10.5, caption=None):
        if caption:
            self.table_no += 1
            self.paragraph(
                f"Bảng {self.table_no}. {caption}",
                align=WD_ALIGN_PARAGRAPH.CENTER,
                italic=True,
                size=11,
                color=MUTED,
                first_indent=False,
                keep=True,
            )
        table = self.doc.add_table(rows=1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.style = "Table Grid"
        hdr = table.rows[0]
        set_repeat_table_header(hdr)
        for i, text in enumerate(headers):
            cell = hdr.cells[i]
            set_cell_shading(cell, TABLE_HEADER)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            r = p.add_run(str(text))
            set_font(r, "Times New Roman", font_size, True, WHITE)
        for row_index, row in enumerate(rows):
            cells = table.add_row().cells
            if row_index % 2 == 1:
                for cell in cells:
                    set_cell_shading(cell, "F7F9FB")
            for i, value in enumerate(row):
                cell = cells[i]
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                set_cell_margins(cell)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(str(value))
                set_font(r, "Times New Roman", font_size, False, INK)
        if widths:
            for row in table.rows:
                for i, width in enumerate(widths):
                    row.cells[i].width = Cm(width)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(0)
        return table

    def note(self, title, text, color=PALE_AMBER, edge=AMBER):
        table = self.doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.style = "Table Grid"
        cell = table.cell(0, 0)
        set_cell_shading(cell, color)
        set_cell_margins(cell, 120, 160, 120, 160)
        p = cell.paragraphs[0]
        p.paragraph_format.first_line_indent = Cm(0)
        r1 = p.add_run(title + ": ")
        set_font(r1, size=11.5, bold=True, color=edge)
        r2 = p.add_run(text)
        set_font(r2, size=11.5, color=INK)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(0)
        return table

    def figure(self, path, caption, width=16.0):
        path = Path(path)
        if not path.exists():
            return
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        run = p.add_run()
        run.add_picture(str(path), width=Cm(width))
        self.fig_no += 1
        cap = self.doc.add_paragraph(style="Caption")
        cap.paragraph_format.first_line_indent = Cm(0)
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cr = cap.add_run(f"Hình {self.fig_no}. {caption}")
        set_font(cr, size=11, italic=True, color=MUTED)
        return p

    def page_break(self):
        self.doc.add_page_break()

    def save(self):
        self.doc.save(OUTPUT_DOCX)


def add_cover(r: ReportBuilder):
    p = r.doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    for text, size, color in [
        ("ĐẠI HỌC ĐÀ NẴNG\n", 14, INK),
        ("TRƯỜNG ĐẠI HỌC BÁCH KHOA\n", 15, INK),
        ("KHOA CÔNG NGHỆ THÔNG TIN\n", 14, INK),
    ]:
        run = p.add_run(text)
        set_font(run, size=size, bold=True, color=color)

    r.paragraph(
        "________________________________________",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        size=12,
        color=INK,
        first_indent=False,
    )
    r.paragraph(
        "BÁO CÁO ĐỒ ÁN",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=25,
        color=INK,
        first_indent=False,
    )
    r.paragraph(
        "PBL3: ĐỒ ÁN CÔNG NGHỆ PHẦN MỀM",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=18,
        color=INK,
        first_indent=False,
    )
    r.paragraph(
        "ĐỀ TÀI",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=14,
        color=MUTED,
        first_indent=False,
    )
    r.paragraph(
        "XÂY DỰNG WEBSITE QUẢN LÝ\nKHÓA HỌC LẬP TRÌNH CODEPATH LMS",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=22,
        color=INK,
        first_indent=False,
    )

    table = r.doc.add_table(rows=2, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    labels = [
        (
            "GIẢNG VIÊN HƯỚNG DẪN",
            INSTRUCTOR,
        ),
        (
            "NHÓM SINH VIÊN THỰC HIỆN",
            "Nhóm 2 – Lớp học phần "
            + COURSE_SECTION
            + "\n"
            + "\n".join(member[0] for member in MEMBERS),
        ),
    ]
    for row, (label, value) in zip(table.rows, labels):
        row.cells[0].width = Cm(6.0)
        row.cells[1].width = Cm(9.0)
        for c in row.cells:
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            set_cell_margins(c, 120, 120, 120, 120)
        p1 = row.cells[0].paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.first_line_indent = Cm(0)
        rr = p1.add_run(label)
        set_font(rr, size=11, bold=True, color=INK)
        p2 = row.cells[1].paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p2.paragraph_format.first_line_indent = Cm(0)
        rr2 = p2.add_run(value)
        set_font(rr2, size=11.5, color=INK)
    r.paragraph(
        "Đà Nẵng, ngày 25 tháng 07 năm 2026",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=13,
        color=INK,
        first_indent=False,
    )


def add_review_sheet(r: ReportBuilder):
    r.page_break()
    r.paragraph(
        "PHIẾU RÀ SOÁT THÔNG TIN TRƯỚC KHI NỘP",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=18,
        color=NAVY,
        first_indent=False,
    )
    r.note(
        "Mục đích",
        "Trang này chỉ dùng trong bản dự thảo gửi giảng viên góp ý. Nhóm xóa trang sau khi đã điền đủ thông tin và trước khi in bản chính thức.",
    )
    rows = [
        ("Tên trường/khoa", "Đại học Đà Nẵng – Trường Đại học Bách khoa – Khoa Công nghệ thông tin", "Đã lấy theo báo cáo PBL3 mẫu"),
        ("Tên đề tài", "Website quản lý khóa học lập trình CodePath LMS", "Đã xác nhận"),
        ("Nhóm", "Nhóm 2", "Đã xác nhận"),
        ("Giảng viên hướng dẫn", INSTRUCTOR, "Đã xác nhận ngày 25/07/2026"),
        ("Thành viên 1", f"{MEMBERS[0][0]} – MSSV: {MEMBERS[0][1]}", MEMBERS[0][2]),
        ("Thành viên 2", f"{MEMBERS[1][0]} – MSSV: {MEMBERS[1][1]}", MEMBERS[1][2]),
        ("Thành viên 3", f"{MEMBERS[2][0]} – MSSV: {MEMBERS[2][1]}", MEMBERS[2][2]),
        ("Thành viên 4", f"{MEMBERS[3][0]} – MSSV: {MEMBERS[3][1]}", MEMBERS[3][2]),
        ("Thành viên 5", f"{MEMBERS[4][0]} – MSSV: {MEMBERS[4][1]}", MEMBERS[4][2]),
        ("Lớp học phần", COURSE_SECTION, "Suy ra từ tên kho mã CNPM-IT2; cần đối chiếu với danh sách lớp"),
        ("Ngày/tháng nộp", SUBMISSION_DATE, "Đã cập nhật theo ngày hoàn thiện báo cáo"),
    ]
    r.table(["Thông tin", "Nội dung đang dùng", "Trạng thái"], rows, [4.1, 7.7, 4.2], 10, "Thông tin cần xác nhận")


def add_front_matter(r: ReportBuilder):
    r.page_break()
    r.paragraph(
        "LỜI CẢM ƠN",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=17,
        color=NAVY,
        first_indent=False,
    )
    r.paragraph(
        "Trong quá trình thực hiện đồ án Công nghệ phần mềm, nhóm em đã nhận được sự hướng dẫn, góp ý và hỗ trợ từ giảng viên phụ trách học phần. Những trao đổi về cách phân tích yêu cầu, tổ chức backlog, thiết kế dữ liệu, kiểm thử và trình bày sản phẩm giúp nhóm không chỉ hoàn thiện một website có thể chạy được mà còn hiểu rõ hơn cách một dự án phần mềm được hình thành và phát triển theo quy trình."
    )
    r.paragraph(
        "Nhóm em xin chân thành cảm ơn giảng viên đã dành thời gian theo dõi tiến độ, chỉ ra các điểm chưa hợp lý và định hướng cách xử lý. Nhóm cũng cảm ơn các bạn đã tham gia dùng thử, phản hồi về giao diện đăng nhập, danh mục khóa học, quá trình học video, bài kiểm tra và chatbot. Những ý kiến này là cơ sở để nhóm sửa lỗi, làm rõ luồng nghiệp vụ và hoàn thiện báo cáo."
    )
    r.paragraph(
        "Do thời gian và kinh nghiệm thực tế còn hạn chế, sản phẩm chắc chắn vẫn còn những điểm cần tiếp tục cải thiện. Nhóm em mong nhận được nhận xét thẳng thắn từ thầy cô để có thể hoàn thiện hệ thống và rút kinh nghiệm cho các đồ án sau."
    )

    r.page_break()
    r.paragraph(
        "LỜI CAM ĐOAN",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=17,
        color=NAVY,
        first_indent=False,
    )
    r.paragraph(
        "Nhóm em cam đoan báo cáo này được xây dựng dựa trên quá trình phân tích, thiết kế, lập trình và kiểm thử sản phẩm CodePath LMS của nhóm. Các tài liệu kỹ thuật, tiêu chuẩn và thư viện tham khảo đều được ghi trong phần tài liệu tham khảo. Những số liệu kiểm thử trong báo cáo được lấy từ lần chạy cục bộ của hệ thống và từ việc đối chiếu trực tiếp với mã nguồn tại thời điểm hoàn thiện báo cáo."
    )
    r.paragraph(
        "Nhóm em chịu trách nhiệm về tính trung thực của nội dung trình bày. Các chức năng chưa hoàn thiện hoặc còn giới hạn được nêu rõ trong phần đánh giá và hướng phát triển, không được mô tả như chức năng đã triển khai."
    )

    r.page_break()
    r.paragraph(
        "NHẬN XÉT CỦA GIẢNG VIÊN",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=17,
        color=NAVY,
        first_indent=False,
    )
    rows = [
        ("Nội dung và mức độ hoàn thành", "\n\n\n"),
        ("Phân tích, thiết kế và quy trình", "\n\n\n"),
        ("Chất lượng sản phẩm và kiểm thử", "\n\n\n"),
        ("Hình thức báo cáo và thuyết trình", "\n\n\n"),
        ("Nhận xét khác", "\n\n\n\n"),
        ("Điểm", "\n"),
    ]
    r.table(["Tiêu chí", "Nhận xét"], rows, [5.2, 10.8], 11)

    r.page_break()
    r.paragraph(
        "MỤC LỤC",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=17,
        color=NAVY,
        first_indent=False,
    )
    p = r.doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p, 'TOC \\o "1-3" \\h \\z \\u', "Nhấn Ctrl+A rồi F9 để cập nhật mục lục.")
    r.note(
        "Cách cập nhật",
        "Trong Microsoft Word, nhấn Ctrl+A và F9 sau khi chỉnh sửa nội dung để cập nhật mục lục và số trang.",
        color=PALE_BLUE,
        edge=BLUE,
    )

    r.page_break()
    r.paragraph(
        "DANH MỤC HÌNH",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=17,
        color=NAVY,
        first_indent=False,
    )
    figures = [
        "Kiến trúc tổng thể CodePath LMS",
        "Biểu đồ ca sử dụng tổng quát",
        "Kế hoạch triển khai theo các chu kỳ ngắn",
        "Biểu đồ hoạt động quy trình học một khóa học",
        "Biểu đồ tuần tự đăng nhập và cấp JWT",
        "Biểu đồ tuần tự cập nhật tiến độ bài học",
        "Biểu đồ tuần tự hỏi đáp với chatbot AI",
        "Biểu đồ tuần tự thanh toán và ghi danh",
        "Sơ đồ thành phần backend",
        "Biểu đồ lớp miền nghiệp vụ",
        "Mô hình dữ liệu quan hệ",
        "Sơ đồ triển khai",
        "Tổng hợp phạm vi kiểm thử",
        "Trang chủ CodePath LMS",
        "Danh mục khóa học",
        "Màn hình đăng nhập",
        "Quản lý khóa học",
        "Quản lý người dùng",
        "Lớp học của tôi",
        "Không gian học theo chương và bài",
        "Chatbot hỗ trợ học tập",
        "Hồ sơ học viên",
        "Bài kiểm tra cuối khóa",
    ]
    for i, name in enumerate(figures, 1):
        r.bullet(f"Hình {i}. {name}")

    r.page_break()
    r.paragraph(
        "DANH MỤC TỪ VIẾT TẮT",
        align=WD_ALIGN_PARAGRAPH.CENTER,
        bold=True,
        size=17,
        color=NAVY,
        first_indent=False,
    )
    abbreviations = [
        ("AI", "Artificial Intelligence", "Trí tuệ nhân tạo"),
        ("API", "Application Programming Interface", "Giao diện lập trình ứng dụng"),
        ("DTO", "Data Transfer Object", "Đối tượng truyền dữ liệu"),
        ("ERD", "Entity Relationship Diagram", "Sơ đồ thực thể – quan hệ"),
        ("JPA", "Java Persistence API", "Chuẩn ánh xạ dữ liệu trong Java"),
        ("JWT", "JSON Web Token", "Chuỗi xác thực có chữ ký"),
        ("LMS", "Learning Management System", "Hệ thống quản lý học tập"),
        ("MCQ", "Multiple Choice Question", "Câu hỏi trắc nghiệm"),
        ("OAuth2", "Open Authorization 2.0", "Cơ chế ủy quyền đăng nhập"),
        ("REST", "Representational State Transfer", "Kiểu thiết kế API web"),
        ("SPA", "Single Page Application", "Ứng dụng web một trang"),
        ("UQ", "Unique Constraint", "Ràng buộc duy nhất"),
    ]
    r.table(["Viết tắt", "Tiếng Anh", "Ý nghĩa trong báo cáo"], abbreviations, [2.2, 6.2, 7.5], 10.5)


def add_chapter_1(r: ReportBuilder):
    r.chapter(1, "Tổng quan đề tài")
    r.heading("1.1. Bối cảnh và lý do chọn đề tài", 2)
    r.paragraph(
        "Nhu cầu tự học lập trình ngày càng phổ biến, nhưng tài liệu thường nằm rải rác ở nhiều nguồn: video trên YouTube, mã nguồn trên GitHub, tài liệu PDF và các trang hỏi đáp. Khi học theo cách này, người học khó theo dõi mình đã học đến đâu, khó biết bài nào còn dang dở và thiếu một bài đánh giá tổng hợp sau khi hoàn thành khóa học. Đối với người quản lý nội dung, việc cập nhật khóa học, sắp xếp chương, bài và câu hỏi cũng mất nhiều thời gian nếu không có một công cụ thống nhất."
    )
    r.paragraph(
        "Từ nhu cầu đó, nhóm em xây dựng CodePath LMS – một website quản lý khóa học lập trình theo hướng gọn, dễ sử dụng và đủ các luồng chính của một hệ thống học tập trực tuyến. Nội dung khóa học được chia theo chương và bài. Mỗi bài sử dụng video YouTube, có câu hỏi trắc nghiệm ôn tập và câu tự luận. Khi người học xem tối thiểu 90% video, hệ thống ghi nhận bài đã hoàn thành. Sau toàn bộ khóa học, người học làm bài kiểm tra cuối khóa và có thể tải chứng chỉ."
    )
    r.paragraph(
        "Đề tài phù hợp với học phần Công nghệ phần mềm vì bao quát nhiều hoạt động: khảo sát yêu cầu, lập Product Vision, quản lý backlog bằng Jira, thiết kế kiến trúc, thiết kế cơ sở dữ liệu, phát triển frontend–backend, tích hợp dịch vụ bên ngoài, kiểm thử và triển khai. Sản phẩm không chỉ dừng ở giao diện minh họa mà có dữ liệu, API và các luồng nghiệp vụ có thể chạy thực tế."
    )

    r.heading("1.2. Mục tiêu của đề tài", 2)
    objectives = [
        "Xây dựng một website cho phép người học tìm kiếm, xem chi tiết và đăng ký khóa học lập trình.",
        "Tổ chức nội dung khóa học theo Chương → Bài học; mỗi bài có video, tài liệu/mã nguồn nếu có, câu hỏi trắc nghiệm và câu tự luận.",
        "Ghi nhận tiến độ xem video theo thời gian thực; chỉ đánh dấu hoàn thành khi đạt tối thiểu 90% nội dung video.",
        "Cung cấp bài kiểm tra cuối khóa, lưu kết quả tốt nhất và tạo chứng chỉ PDF.",
        "Hỗ trợ đăng ký, xác thực email, đăng nhập JWT, đăng nhập Google và quên mật khẩu.",
        "Cung cấp trang quản trị khóa học, bài học, người dùng và câu hỏi.",
        "Tích hợp chatbot AI để giải thích kiến thức lập trình và hướng dẫn sử dụng LMS trong phạm vi được kiểm soát.",
        "Thử nghiệm luồng thanh toán bằng VietQR và xác nhận giao dịch qua webhook SePay.",
        "Triển khai phiên bản trình diễn trên Render, sử dụng Supabase PostgreSQL làm cơ sở dữ liệu.",
    ]
    for item in objectives:
        r.bullet(item)

    r.heading("1.3. Phạm vi hệ thống", 2)
    r.heading("1.3.1. Phạm vi đã triển khai", 3)
    for item in [
        "Hai nhóm người dùng đang hoạt động là ADMIN và USER. Vai trò Instructor được xác định là hướng mở rộng, chưa tách thành phân hệ riêng.",
        "Danh mục khóa học công khai, bộ lọc phía giao diện, chi tiết khóa học, đăng ký học và trang Lớp học của tôi.",
        "Quản lý chương, bài học, câu hỏi ôn tập từng bài, bài kiểm tra cuối khóa, tiến độ và chứng chỉ.",
        "Đăng nhập email/mật khẩu, Google OAuth2, xác thực email, đặt lại mật khẩu qua email và phân quyền API.",
        "Thảo luận, phản hồi, hồ sơ cá nhân, ảnh đại diện, chatbot AI và tích hợp thanh toán thử nghiệm.",
    ]:
        r.bullet(item)
    r.heading("1.3.2. Ngoài phạm vi phiên bản hiện tại", 3)
    for item in [
        "Chưa có cổng quản trị dành riêng cho giảng viên; quyền tạo nội dung hiện nằm ở ADMIN.",
        "Chưa lưu và chấm tự động câu tự luận của từng bài theo thang điểm; phần tự luận dùng để người học tự diễn giải và ôn tập.",
        "Chatbot chưa phải hệ thống RAG: chưa truy vấn trực tiếp nội dung khóa học, tệp PDF hoặc mã nguồn trước khi trả lời.",
        "Chưa có ứng dụng di động riêng, lớp học trực tiếp, chấm bài lập trình bằng sandbox và hệ thống thông báo thời gian thực.",
        "Môi trường triển khai miễn phí có thể mất thời gian khởi động lại sau khi tạm ngủ và bị giới hạn tài nguyên; đây chưa phải cấu hình dành cho hệ thống quy mô lớn.",
    ]:
        r.bullet(item)

    r.heading("1.4. Đối tượng sử dụng", 2)
    r.table(
        ["Đối tượng", "Nhu cầu chính", "Chức năng tương ứng"],
        [
            ("Học viên", "Tìm khóa học phù hợp, học theo lộ trình, theo dõi kết quả", "Danh mục, lớp học, video, tiến độ, quiz, chứng chỉ, chatbot"),
            ("Quản trị viên", "Quản lý nội dung và người dùng", "Dashboard, CRUD khóa học/bài học/câu hỏi, quản lý tài khoản"),
            ("Nhóm vận hành", "Theo dõi hệ thống và tích hợp", "Render logs, Supabase, cấu hình email, Groq, SePay"),
        ],
        [3.3, 6.2, 6.8],
        10.5,
        "Nhóm đối tượng sử dụng",
    )

    r.heading("1.5. Sản phẩm bàn giao", 2)
    for item in [
        "Mã nguồn frontend ReactJS và backend Spring Boot trong cùng kho Git.",
        "Cơ sở dữ liệu PostgreSQL trên Supabase và dữ liệu mẫu phục vụ trình diễn.",
        "Website chạy local và bản triển khai trên Render.",
        "Tài liệu Product Vision, SDD, Scrum/Jira, test case, nội dung slide và báo cáo đồ án.",
        "Bộ ảnh giao diện và các sơ đồ phân tích, thiết kế của hệ thống.",
    ]:
        r.bullet(item)


def add_chapter_2(r: ReportBuilder):
    r.chapter(2, "Tổ chức và quản lý dự án")
    r.heading("2.1. Cách tiếp cận", 2)
    r.paragraph(
        "Nhóm em lựa chọn cách tổ chức gần với Scrum vì phạm vi đề tài có thay đổi trong quá trình thực hiện. Sau mỗi lần chạy thử, nhóm phát hiện thêm các vấn đề như cấu trúc khóa học chưa có chương, trang quiz chưa có dữ liệu, tiến độ video có thể bị lùi, đường dẫn đăng xuất trên Render trả về Not Found hoặc backend phản hồi chậm ở lần truy cập đầu tiên. Việc chia công việc thành các Sprint ngắn giúp nhóm đưa chức năng vào chạy sớm, nhận phản hồi rồi điều chỉnh backlog."
    )
    r.paragraph(
        "Theo Scrum Guide 2020, Scrum nhấn mạnh tính minh bạch, kiểm tra và thích nghi. Trong phạm vi đồ án, nhóm áp dụng các nội dung phù hợp gồm Product Backlog, Sprint Backlog, Sprint Planning, cập nhật trạng thái trên Jira, Sprint Review và tiêu chí hoàn thành. Nhóm tập trung vào việc làm rõ đầu việc, người phụ trách, kết quả cần đạt và cách kiểm tra thay vì áp dụng hình thức."
    )

    r.heading("2.2. Phân công nhiệm vụ", 2)
    assignments = [
        ("Nguyễn Thanh Hồng", "PM/BA/Docs", "Làm rõ phạm vi; xây dựng Product Vision; chia user story; tổng hợp tài liệu; phối hợp chuẩn bị báo cáo và slide."),
        ("Bùi Quốc Việt", "Scrum Master/Jira Manager", "Tổ chức backlog, Sprint; cập nhật Jira; theo dõi trạng thái và trở ngại; hỗ trợ kiểm tra tiêu chí Done."),
        ("Nguyễn Doãn Huy", "Backend Developer", "Spring Boot, JWT và phân quyền; API người dùng, khóa học, bài học, tiến độ, quiz, assessment, thanh toán và chứng chỉ."),
        ("Vũ Thị Thu Hướng", "Frontend Developer", "ReactJS; trang công khai, đăng nhập, khóa học, lớp học, dashboard quản trị, quiz, hồ sơ, chứng chỉ và kết nối API."),
        ("Đào Nguyên Anh", "QA/Tester, Database/DevOps", "Thiết kế/đối chiếu schema Supabase; lập test case; kiểm thử luồng; hỗ trợ cấu hình Render, Supabase và tổng hợp lỗi."),
    ]
    r.table(["Thành viên", "Vai trò chính", "Nhiệm vụ"], assignments, [3.5, 3.5, 9.3], 9.8, "Phân công thành viên")
    r.note(
        "Nguyên tắc phối hợp",
        "Vai trò trong bảng là đầu mối chính. Các thành viên vẫn review chéo, kiểm thử và hỗ trợ tài liệu; không xem mỗi chức năng là phần việc tách biệt hoàn toàn.",
        color=PALE_BLUE,
        edge=BLUE,
    )

    r.heading("2.3. Kế hoạch triển khai", 2)
    r.figure(r.diagrams["timeline"], "Kế hoạch triển khai theo các chu kỳ ngắn")
    r.table(
        ["Giai đoạn", "Mục tiêu", "Sản phẩm đầu ra"],
        [
            ("Khởi tạo", "Xác định vấn đề và đối tượng sử dụng", "Product Vision, phạm vi ban đầu"),
            ("Phân tích", "Tách Epic/User Story và ưu tiên backlog", "Jira backlog, tiêu chí chấp nhận"),
            ("Nền tảng", "Thiết lập dự án, dữ liệu và xác thực", "React, Spring Boot, Supabase, JWT"),
            ("Khóa học", "Hoàn thiện CRUD và trang công khai", "Danh mục, chi tiết, dashboard"),
            ("Học tập", "Xây dựng chương, bài và tiến độ", "YouTube player, mốc 90%, câu hỏi từng bài"),
            ("Đánh giá", "Quiz cuối khóa và chứng chỉ", "Assessment 5 câu, điểm số, PDF"),
            ("Tích hợp", "AI, email, Google, thanh toán", "Chatbot, OAuth2, SMTP, VietQR/SePay"),
            ("Hoàn thiện", "Kiểm thử, sửa lỗi, tối ưu và tài liệu", "Phiên bản chạy thử, báo cáo kiểm thử và báo cáo đồ án"),
        ],
        [3.1, 6.0, 7.2],
        10,
        "Các giai đoạn thực hiện",
    )

    r.heading("2.4. Quản lý backlog và trạng thái", 2)
    r.paragraph(
        "Backlog được tổ chức theo Epic và User Story trên Jira. Tên story dùng tiền tố [DB], [BE], [FE] để thể hiện nhóm công việc, nhưng trạng thái chỉ được chuyển Done khi chức năng có thể kiểm tra trong sản phẩm. Với story có mô tả rộng hơn hiện trạng, nhóm điều chỉnh lại mô tả theo đúng hướng đã làm thay vì ghi nhận một chức năng chưa tồn tại. Ví dụ, mô hình hiện tại là Khóa học → Chương → Bài học; vai trò đang dùng là ADMIN/USER; lưu trữ video dùng liên kết YouTube thay vì upload tệp trực tiếp."
    )
    r.table(
        ["Trạng thái", "Ý nghĩa áp dụng", "Điều kiện chuyển"],
        [
            ("To Do", "Đã xác định nhưng chưa bắt đầu", "Có mô tả, mức ưu tiên và người dự kiến phụ trách"),
            ("In Progress", "Đang phát triển hoặc đang sửa", "Đã có mã nguồn hoặc kết quả thực hiện bước đầu"),
            ("In Review", "Đã có kết quả để kiểm tra", "Chạy local được, chờ review hoặc kiểm thử"),
            ("Done", "Đạt tiêu chí hoàn thành", "Mã chạy được, luồng chính đạt, tài liệu/mô tả Jira cập nhật"),
        ],
        [3.0, 6.2, 7.0],
        10.3,
        "Quy ước trạng thái Jira",
    )

    r.heading("2.5. Tiêu chí hoàn thành", 2)
    for item in [
        "Mã nguồn biên dịch được và không làm hỏng luồng đang hoạt động.",
        "API có xử lý dữ liệu hợp lệ, dữ liệu sai cơ bản và quyền truy cập tương ứng.",
        "Frontend gọi đúng API, có trạng thái tải/lỗi và không phát sinh lỗi runtime ở luồng chính.",
        "Cấu trúc dữ liệu được cập nhật đồng bộ với entity; không đưa mật khẩu hoặc API key vào Git.",
        "Có kết quả kiểm tra kèm theo, chẳng hạn kết quả gọi API, ảnh giao diện hoặc kịch bản kiểm tra trực tiếp.",
        "Mô tả Jira phản ánh đúng những gì đã triển khai, bao gồm phần chưa hoàn thiện nếu còn.",
    ]:
        r.bullet(item)

    r.heading("2.6. Quản lý rủi ro", 2)
    risks = [
        ("Backend Render khởi động chậm", "Cao", "Trang tải chậm hoặc webhook hết thời gian chờ", "Dùng bộ nhớ đệm; chỉnh HikariCP; hiển thị trạng thái tải; cân nhắc gói luôn hoạt động"),
        ("Supabase/Render miễn phí hết hạn hoặc pause", "Cao", "Mất kết nối dữ liệu", "Theo dõi trạng thái; dùng Supabase chính; lưu schema/seed; sao lưu trước hạn"),
        ("Sai cấu hình môi trường", "Cao", "Không đăng nhập, gửi email hoặc gọi AI", "Tách .env; cung cấp .env.example; kiểm tra biến bắt buộc"),
        ("Webhook giả hoặc sai số tiền", "Cao", "Ghi danh sai", "Kiểm tra API key, payment code, số tiền và transaction ID duy nhất"),
        ("Video ngoài bị xóa", "Trung bình", "Không học được bài", "Lưu URL theo bài; kiểm tra định kỳ; có thể thay URL trong trang quản trị"),
        ("Chatbot trả lời ngoài phạm vi", "Trung bình", "Thông tin không phù hợp", "System prompt, giới hạn độ dài/lịch sử; nêu rõ AI chỉ hỗ trợ tham khảo"),
        ("Mô tả báo cáo vượt quá sản phẩm", "Trung bình", "Khó giải thích khi giảng viên đánh giá", "Kiểm tra trực tiếp mã nguồn và phân biệt rõ phần hiện tại với hướng phát triển"),
    ]
    r.table(["Rủi ro", "Mức", "Ảnh hưởng", "Biện pháp"], risks, [4.0, 1.8, 4.2, 6.2], 9.4, "Danh sách rủi ro chính")

    r.heading("2.7. Tiến độ tại thời điểm báo cáo", 2)
    r.paragraph(
        "Phiên bản hiện tại đã hoàn thành luồng chính từ đăng ký/đăng nhập, xem khóa học, ghi danh, học theo chương – bài, ghi tiến độ, làm bài kiểm tra, xem hồ sơ đến tải chứng chỉ. Trang quản trị đã có quản lý khóa học, bài học, người dùng và câu hỏi. Các tích hợp AI, Google OAuth, email và SePay đã có mã nguồn và cấu hình. Những phần cần tiếp tục hoàn thiện chủ yếu nằm ở độ ổn định môi trường miễn phí, kiểm thử tự động sâu hơn, phân hệ Instructor và chấm bài tự luận."
    )


def add_chapter_3(r: ReportBuilder):
    r.chapter(3, "Khảo sát và phân tích yêu cầu")
    r.heading("3.1. Mô tả nghiệp vụ tổng quát", 2)
    r.paragraph(
        "CodePath LMS phục vụ hai luồng nghiệp vụ chính. Luồng thứ nhất dành cho học viên: tạo tài khoản, xác thực email, chọn khóa học, thanh toán hoặc ghi danh, học từng bài, làm câu hỏi ôn tập, theo dõi tiến độ, làm bài kiểm tra cuối khóa và nhận chứng chỉ. Luồng thứ hai dành cho quản trị viên: quản lý tài khoản, khóa học, chương, bài, câu hỏi và theo dõi dữ liệu học tập."
    )
    r.paragraph(
        "Khóa học không được trình bày như một danh sách video phẳng. Mỗi khóa học gồm nhiều chương; mỗi chương gồm nhiều bài. Bài học liên kết tới một video YouTube và có thể kèm tài liệu hoặc mã nguồn. Phía backend lưu chapterTitle, chapterOrder và lessonOrder để frontend nhóm, sắp xếp ổn định. Cách tổ chức này phù hợp với lộ trình học lập trình, đồng thời cho phép quản trị viên mở rộng nội dung mà không phải sửa mã giao diện."
    )

    r.heading("3.2. Tác nhân", 2)
    r.table(
        ["Tác nhân", "Quyền và trách nhiệm", "Giới hạn"],
        [
            ("Khách", "Xem trang chủ, danh mục, chi tiết; đăng ký và đăng nhập", "Không truy cập lớp học, tiến độ và trang quản trị"),
            ("Học viên (USER)", "Quản lý hồ sơ; ghi danh; học bài; làm quiz; thảo luận; hỏi chatbot; tải chứng chỉ", "Không sửa dữ liệu khóa học hoặc người dùng khác"),
            ("Quản trị viên (ADMIN)", "Toàn bộ quyền USER và quyền quản trị dữ liệu", "Các thao tác phải qua API được bảo vệ"),
            ("Dịch vụ ngoài", "Google, Gmail, YouTube, Groq, SePay gửi/nhận dữ liệu tích hợp", "Chỉ dùng theo hợp đồng API và biến môi trường"),
        ],
        [3.3, 8.2, 4.7],
        10,
        "Tác nhân của hệ thống",
    )
    r.figure(r.diagrams["use_case"], "Biểu đồ ca sử dụng tổng quát")

    r.heading("3.3. Yêu cầu chức năng", 2)
    functional = [
        ("FR-01", "Đăng ký tài khoản", "Hệ thống tạo tài khoản USER, mã hóa mật khẩu và gửi email xác thực."),
        ("FR-02", "Đăng nhập", "Cho phép đăng nhập email/mật khẩu hoặc Google; cấp JWT khi hợp lệ."),
        ("FR-03", "Khôi phục mật khẩu", "Gửi liên kết đặt lại có token hết hạn và chỉ dùng một lần."),
        ("FR-04", "Danh mục khóa học", "Hiển thị khóa học công khai, tìm kiếm, lọc và xem chi tiết."),
        ("FR-05", "Ghi danh/thanh toán", "Tạo yêu cầu thanh toán, nhận webhook và tạo Learning khi giao dịch hợp lệ."),
        ("FR-06", "Học theo chương và bài", "Hiển thị playlist theo chapterOrder và lessonOrder; phát video YouTube."),
        ("FR-07", "Theo dõi tiến độ", "Lưu mốc xem lớn nhất, tỷ lệ và trạng thái hoàn thành khi đạt 90%."),
        ("FR-08", "Ôn tập từng bài", "Hiển thị một câu trắc nghiệm và một câu tự luận gắn với bài."),
        ("FR-09", "Bài kiểm tra cuối khóa", "Lấy câu hỏi theo khóa học, chấm tự động và lưu điểm tốt nhất."),
        ("FR-10", "Chứng chỉ", "Hiển thị kết quả hoàn thành và tải chứng chỉ PDF."),
        ("FR-11", "Chatbot AI", "Giải đáp kiến thức lập trình/LMS, có giới hạn độ dài, lịch sử và chủ đề."),
        ("FR-12", "Thảo luận/phản hồi", "Cho phép xem và gửi nội dung gắn với khóa học."),
        ("FR-13", "Quản lý khóa học", "ADMIN thêm, sửa, xóa khóa học, chương, bài và câu hỏi."),
        ("FR-14", "Quản lý người dùng", "ADMIN xem, cập nhật hoặc xóa người dùng theo quy tắc."),
        ("FR-15", "Hồ sơ cá nhân", "Người dùng cập nhật thông tin và ảnh đại diện."),
    ]
    r.table(["Mã", "Tên yêu cầu", "Mô tả"], functional, [2.0, 4.5, 9.7], 9.8, "Yêu cầu chức năng")

    r.heading("3.4. Yêu cầu phi chức năng", 2)
    nonfunctional = [
        ("NFR-01", "Bảo mật", "Mật khẩu được mã hóa; API dùng JWT; thao tác quản trị kiểm tra role; secret chỉ nằm ở backend."),
        ("NFR-02", "Hiệu năng", "Danh mục và bài học có cache; kết nối DB dùng pool; giao diện có trạng thái tải."),
        ("NFR-03", "Khả dụng", "Luồng chính có thông báo lỗi bằng tiếng Việt; có thể chạy local khi dịch vụ deploy chậm."),
        ("NFR-04", "Tương thích", "Giao diện hoạt động trên trình duyệt hiện đại và co giãn theo màn hình."),
        ("NFR-05", "Dễ bảo trì", "Tách controller/service/repository/entity; frontend tách pages, components và api services."),
        ("NFR-06", "Toàn vẹn dữ liệu", "Email, payment code và transaction id có ràng buộc duy nhất; quan hệ dùng khóa ngoại."),
        ("NFR-07", "Theo dõi lỗi", "Backend ghi log; Render và SePay cung cấp lịch sử request/webhook."),
        ("NFR-08", "Riêng tư", "Không công khai mật khẩu, JWT secret, database password, OAuth secret và API key."),
    ]
    r.table(["Mã", "Nhóm", "Yêu cầu"], nonfunctional, [2.0, 3.3, 10.9], 10, "Yêu cầu phi chức năng")

    r.heading("3.5. Quy tắc nghiệp vụ", 2)
    rules = [
        ("BR-01", "Một email chỉ thuộc một tài khoản."),
        ("BR-02", "Tài khoản không hoạt động hoặc chưa đáp ứng điều kiện xác thực không được cấp quyền như tài khoản hợp lệ."),
        ("BR-03", "Bài học được sắp xếp theo chapterOrder rồi lessonOrder."),
        ("BR-04", "Tiến độ xem chỉ tăng; hệ thống lưu max(mốc cũ, mốc mới)."),
        ("BR-05", "Bài học hoàn thành khi playedTime / duration ≥ 90%."),
        ("BR-06", "Bài kiểm tra cuối khóa lấy câu hỏi gắn với đúng courseId và chấm theo đáp án lưu ở backend."),
        ("BR-07", "Khi làm lại bài kiểm tra, hệ thống giữ kết quả tốt nhất phục vụ hồ sơ/chứng chỉ."),
        ("BR-08", "Chỉ ADMIN được tạo, cập nhật, xóa khóa học, bài học và câu hỏi."),
        ("BR-09", "Thanh toán chỉ chuyển PAID khi đúng mã, đúng số tiền và webhook hợp lệ."),
        ("BR-10", "Một giao dịch SePay không được ghi nhận hai lần."),
        ("BR-11", "Chatbot chỉ định hướng trả lời chủ đề lập trình và cách sử dụng LMS; câu trả lời mang tính hỗ trợ."),
    ]
    r.table(["Mã", "Nội dung"], rules, [2.2, 14.0], 10.2, "Quy tắc nghiệp vụ")

    r.heading("3.6. Đặc tả ca sử dụng", 2)
    use_cases = [
        {
            "id": "UC-01",
            "name": "Đăng ký và xác thực email",
            "actor": "Khách",
            "pre": "Email chưa tồn tại.",
            "main": "1) Nhập thông tin; 2) Frontend gửi đăng ký; 3) Backend kiểm tra và mã hóa mật khẩu; 4) Tạo USER; 5) Gửi email xác thực; 6) Người dùng mở liên kết; 7) Backend xác nhận token.",
            "alt": "Email trùng, dữ liệu thiếu, token sai/hết hạn hoặc gửi mail lỗi.",
            "post": "Tài khoản được tạo; trạng thái xác thực được cập nhật khi liên kết hợp lệ.",
        },
        {
            "id": "UC-02",
            "name": "Đăng nhập và cấp JWT",
            "actor": "Học viên/Quản trị viên",
            "pre": "Có tài khoản hợp lệ và đang hoạt động.",
            "main": "1) Nhập email/mật khẩu; 2) API xác thực; 3) So khớp mật khẩu đã mã hóa; 4) Sinh JWT chứa thông tin cần thiết; 5) Frontend lưu phiên; 6) Điều hướng theo vai trò.",
            "alt": "Sai thông tin, tài khoản bị khóa hoặc backend không phản hồi.",
            "post": "Người dùng truy cập được các API phù hợp với role.",
        },
        {
            "id": "UC-03",
            "name": "Quên và đặt lại mật khẩu",
            "actor": "Khách",
            "pre": "Email đã đăng ký.",
            "main": "1) Gửi email; 2) Backend tạo token ngẫu nhiên có hạn; 3) Gửi liên kết; 4) Người dùng nhập mật khẩu mới; 5) Backend kiểm tra token; 6) Mã hóa và cập nhật mật khẩu; 7) Đánh dấu token đã dùng.",
            "alt": "Không tiết lộ email có tồn tại hay không; token hết hạn/đã dùng bị từ chối.",
            "post": "Mật khẩu mới có hiệu lực, token cũ không tái sử dụng.",
        },
        {
            "id": "UC-04",
            "name": "Tìm và xem khóa học",
            "actor": "Khách/Học viên",
            "pre": "Không yêu cầu đăng nhập đối với nội dung công khai.",
            "main": "1) Mở danh mục; 2) Backend trả danh sách; 3) Frontend tìm kiếm/lọc theo tên, danh mục, cấp độ; 4) Mở chi tiết; 5) Xem mô tả và cấu trúc nội dung.",
            "alt": "Không có dữ liệu hoặc backend chậm: hiển thị trạng thái tải/lỗi.",
            "post": "Người dùng chọn được khóa học cần xem/đăng ký.",
        },
        {
            "id": "UC-05",
            "name": "Thanh toán và ghi danh",
            "actor": "Học viên, SePay",
            "pre": "Người dùng đã đăng nhập và chưa sở hữu khóa học.",
            "main": "1) Tạo payment PENDING; 2) Nhận QR/mã thanh toán; 3) Chuyển khoản; 4) SePay gửi webhook; 5) Backend kiểm tra API key, mã, số tiền; 6) Cập nhật PAID; 7) Tạo Learning.",
            "alt": "Sai số tiền/mã, giao dịch trùng hoặc webhook sai khóa bị từ chối.",
            "post": "Khóa học xuất hiện trong Lớp học của tôi sau giao dịch hợp lệ.",
        },
        {
            "id": "UC-06",
            "name": "Học bài và cập nhật tiến độ",
            "actor": "Học viên",
            "pre": "Đã ghi danh và có quyền xem khóa học.",
            "main": "1) Chọn chương/bài; 2) Phát video YouTube; 3) Frontend gửi playedTime, duration; 4) Backend lưu mốc lớn nhất; 5) Tính tỷ lệ; 6) Nếu đạt 90%, đánh dấu completed; 7) Tổng hợp tiến độ khóa học.",
            "alt": "Mạng gián đoạn: giữ mốc đã lưu; duration không hợp lệ: không đánh dấu hoàn thành.",
            "post": "Tiến độ bài và khóa học được cập nhật nhất quán.",
        },
        {
            "id": "UC-07",
            "name": "Làm câu hỏi ôn tập từng bài",
            "actor": "Học viên",
            "pre": "Bài học có dữ liệu câu hỏi.",
            "main": "1) Xem câu trắc nghiệm; 2) Chọn đáp án; 3) Hệ thống phản hồi đúng/sai; 4) Viết câu trả lời tự luận để tự hệ thống hóa kiến thức; 5) Lưu dữ liệu phù hợp với tiến độ.",
            "alt": "Bài chưa có câu hỏi: giao diện thông báo nội dung đang cập nhật.",
            "post": "Người học biết phần kiến thức cần xem lại.",
        },
        {
            "id": "UC-08",
            "name": "Làm bài kiểm tra cuối khóa",
            "actor": "Học viên",
            "pre": "Đã truy cập khóa học; course có câu hỏi assessment.",
            "main": "1) Lấy 5 câu hỏi; 2) Chọn một đáp án mỗi câu; 3) Nộp bài; 4) Frontend đối chiếu đáp án đang nhận từ API; 5) Tính phần trăm; 6) Backend lưu kết quả tốt nhất; 7) Hiển thị đạt/chưa đạt.",
            "alt": "Chưa trả lời đủ hoặc mất kết nối: yêu cầu kiểm tra lại, không ghi kết quả sai.",
            "post": "Điểm tốt nhất được dùng cho hồ sơ và chứng chỉ.",
        },
        {
            "id": "UC-09",
            "name": "Tải chứng chỉ PDF",
            "actor": "Học viên",
            "pre": "Có kết quả khóa học đáp ứng điều kiện hiển thị chứng chỉ.",
            "main": "1) Mở trang chứng chỉ; 2) Hệ thống lấy tên, khóa học, điểm và mã chứng chỉ; 3) Render mẫu CodePath; 4) Chuyển vùng HTML sang ảnh; 5) Ghi vào PDF; 6) Tải xuống.",
            "alt": "Thiếu dữ liệu khóa học: hiển thị trạng thái an toàn, không truy cập thuộc tính undefined.",
            "post": "Người học nhận tệp PDF có nội dung đầy đủ.",
        },
        {
            "id": "UC-10",
            "name": "Hỏi chatbot AI",
            "actor": "Khách/Học viên",
            "pre": "Backend có cấu hình GROQ_API_KEY và kết nối dịch vụ.",
            "main": "1) Nhập câu hỏi; 2) Frontend gửi nội dung/lịch sử; 3) Backend kiểm tra giới hạn; 4) Gắn system prompt; 5) Gọi Groq; 6) Trả câu trả lời; 7) Hiển thị trong widget.",
            "alt": "Câu hỏi rỗng/quá dài, ngoài chủ đề, dịch vụ lỗi hoặc timeout: trả thông báo phù hợp.",
            "post": "Người dùng nhận giải thích tham khảo trong ngữ cảnh lập trình/LMS.",
        },
        {
            "id": "UC-11",
            "name": "Quản lý khóa học và bài học",
            "actor": "ADMIN",
            "pre": "Đăng nhập bằng tài khoản ADMIN.",
            "main": "1) Mở dashboard; 2) Xem danh sách; 3) Thêm/sửa/xóa khóa học; 4) Mở quản lý bài; 5) nhập chapterTitle/order, lessonOrder, video, câu hỏi; 6) Lưu; 7) cache liên quan được làm mới.",
            "alt": "Thiếu trường bắt buộc, trùng thứ tự hoặc không đủ quyền: không ghi dữ liệu.",
            "post": "Danh mục và không gian học phản ánh dữ liệu mới.",
        },
        {
            "id": "UC-12",
            "name": "Quản lý người dùng",
            "actor": "ADMIN",
            "pre": "Đăng nhập bằng tài khoản ADMIN.",
            "main": "1) Mở danh sách; 2) Xem thông tin; 3) cập nhật trạng thái/vai trò hoặc thông tin; 4) xác nhận thao tác; 5) backend lưu thay đổi.",
            "alt": "Không đủ quyền hoặc dữ liệu không hợp lệ.",
            "post": "Tài khoản được quản lý theo chính sách hệ thống.",
        },
    ]
    for uc in use_cases:
        r.heading(f"3.6.{int(uc['id'].split('-')[1])}. {uc['id']} – {uc['name']}", 3)
        r.table(
            ["Thuộc tính", "Nội dung"],
            [
                ("Tác nhân", uc["actor"]),
                ("Tiền điều kiện", uc["pre"]),
                ("Luồng chính", uc["main"]),
                ("Ngoại lệ/thay thế", uc["alt"]),
                ("Hậu điều kiện", uc["post"]),
            ],
            [4.0, 12.2],
            9.6,
        )


def add_chapter_4(r: ReportBuilder):
    r.chapter(4, "Phân tích và thiết kế hệ thống")
    r.heading("4.1. Kiến trúc tổng thể", 2)
    r.paragraph(
        "Hệ thống được tổ chức theo mô hình web ba lớp. Trình duyệt chạy ứng dụng ReactJS, chịu trách nhiệm hiển thị và quản lý trạng thái giao diện. Frontend gọi REST API của Spring Boot bằng JSON và đính kèm JWT trong các yêu cầu cần xác thực. Backend xử lý nghiệp vụ, kiểm tra quyền và truy cập PostgreSQL thông qua Spring Data JPA. Các tích hợp bên ngoài đều đi qua backend hoặc cơ chế nhúng phù hợp, giúp hạn chế để lộ khóa bí mật."
    )
    r.figure(r.diagrams["architecture"], "Kiến trúc tổng thể CodePath LMS")
    r.table(
        ["Lớp", "Trách nhiệm", "Công nghệ"],
        [
            ("Presentation", "Hiển thị, điều hướng, form, trạng thái tải/lỗi, gọi API", "ReactJS, React Router, Axios, CSS"),
            ("Application", "REST API, xác thực, nghiệp vụ, tích hợp, cache", "Java, Spring Boot, Spring Security, Caffeine"),
            ("Data", "Lưu người dùng, khóa học, tiến độ, điểm, thanh toán", "PostgreSQL, Supabase, Spring Data JPA"),
            ("External", "Video, AI, email, OAuth, thanh toán", "YouTube, Groq, Gmail/Google, SePay"),
        ],
        [3.2, 7.5, 6.0],
        10,
        "Phân lớp kiến trúc",
    )

    r.heading("4.2. Biểu đồ hoạt động", 2)
    r.figure(r.diagrams["activity"], "Biểu đồ hoạt động quy trình học một khóa học")
    r.paragraph(
        "Điểm quan trọng của luồng là tiến độ không phụ thuộc hoàn toàn vào giao diện. Frontend gửi mốc phát và tổng thời lượng, nhưng backend mới là nơi so sánh mốc cũ, tính tỷ lệ và quyết định completed. Vì vậy người dùng tải lại trang hoặc kéo lùi video không làm mất mốc đã đạt. Ngưỡng 90% tạo khoảng dung sai cho phần kết video và các sai khác nhỏ của trình phát."
    )

    r.heading("4.3. Biểu đồ tuần tự", 2)
    r.heading("4.3.1. Đăng nhập và JWT", 3)
    r.figure(r.diagrams["seq_login"], "Biểu đồ tuần tự đăng nhập và cấp JWT")
    r.paragraph(
        "Backend nhận thông tin đăng nhập, tìm người dùng, kiểm tra mật khẩu đã mã hóa và chỉ sinh JWT khi tài khoản hợp lệ. Token được frontend sử dụng cho các request cần bảo vệ. Phiên bản hiện tại tập trung vào access token; cơ chế refresh token hoàn chỉnh được xếp vào hướng phát triển thay vì mô tả là đã có."
    )
    r.heading("4.3.2. Tiến độ video", 3)
    r.figure(r.diagrams["seq_progress"], "Biểu đồ tuần tự cập nhật tiến độ bài học")
    r.heading("4.3.3. Chatbot AI", 3)
    r.figure(r.diagrams["seq_ai"], "Biểu đồ tuần tự hỏi đáp với chatbot AI")
    r.heading("4.3.4. Thanh toán và ghi danh", 3)
    r.figure(r.diagrams["seq_payment"], "Biểu đồ tuần tự thanh toán và ghi danh")

    r.heading("4.4. Thiết kế thành phần backend", 2)
    r.figure(r.diagrams["components"], "Sơ đồ thành phần backend")
    r.paragraph(
        "Controller chỉ tiếp nhận HTTP request và trả response; các quy tắc nghiệp vụ nằm trong Service; Repository chịu trách nhiệm truy vấn; Entity ánh xạ bảng và DTO định nghĩa dữ liệu vào/ra. Cấu trúc này giúp nhóm kiểm soát thay đổi: ví dụ điều chỉnh ngưỡng hoàn thành video chỉ cần sửa dịch vụ tiến độ, không cần thay đổi cách ánh xạ bảng hoặc toàn bộ controller."
    )

    r.heading("4.5. Biểu đồ lớp miền nghiệp vụ", 2)
    r.figure(r.diagrams["class_diagram"], "Biểu đồ lớp miền nghiệp vụ", width=16.2)
    r.paragraph(
        "Biểu đồ lớp tập trung vào luồng học tập cốt lõi. User và Course liên kết với nhau qua Learning; Course có nhiều CourseLesson; LessonProgress nối User với từng CourseLesson để lưu tiến độ đến từng bài. Các lớp phục vụ bài kiểm tra và thanh toán được trình bày trong mô hình dữ liệu ở phần tiếp theo để hình không quá dày và khó đọc."
    )

    r.heading("4.6. Thiết kế cơ sở dữ liệu", 2)
    r.figure(r.diagrams["erd"], "Mô hình dữ liệu quan hệ của CodePath LMS", width=16.2)
    r.paragraph(
        "Mô hình dữ liệu sử dụng UUID cho phần lớn khóa chính để tránh phụ thuộc vào số tăng dần và phù hợp khi tích hợp dữ liệu từ nhiều môi trường. Quan hệ nhiều–nhiều giữa người dùng và khóa học được tách qua bảng learning. Tiến độ bài học có cặp user–lesson làm định danh nghiệp vụ; kết quả cuối khóa và thanh toán gắn đồng thời với người dùng và khóa học."
    )

    data_dictionary = [
        ("users", "id, username, email, password, role, is_active, profile fields, created_at, updated_at", "Tài khoản và hồ sơ; email duy nhất; mật khẩu dạng hash."),
        ("course", "course_id, course_name, instructor, category, level, description, p_link, y_link", "Thông tin khóa học công khai và ảnh/liên kết."),
        ("course_lessons", "lesson_id, course_id, chapter_title/order, title, description, video_url, material_url, source_code_url, lesson_order, review..., essay_question", "Nội dung bài theo chương; video YouTube và câu hỏi từng bài."),
        ("learning", "id, user_id, course_id", "Bản ghi ghi danh của học viên vào khóa học."),
        ("lesson_progress", "id, user_id, lesson_id, played_time, duration, completed, selected_review_answer, essay_answer, review_passed, updated_at", "Mốc xem và hoạt động ôn tập theo bài."),
        ("progress", "id, user_id, course_id, progress/duration fields", "Dữ liệu tiến độ tổng hợp tương thích với luồng cũ."),
        ("questions", "id, course_id, question, option1..4, answer", "Ngân hàng câu hỏi trắc nghiệm cuối khóa."),
        ("assessment", "id, course_id, user_id, marks", "Kết quả tốt nhất của bài kiểm tra cuối khóa."),
        ("course_payments", "id, payment_code, user_id, course_id, amount, status, sepay_transaction_id, created_at, paid_at", "Yêu cầu/giao dịch thanh toán; mã và transaction duy nhất."),
        ("feedback", "id, course_id, comment", "Phản hồi gắn với khóa học."),
        ("discussion", "id, course_id, user_name, content, time", "Tin nhắn thảo luận theo khóa học."),
        ("password_reset_tokens", "id, token, user_id, expires_at, used, created_at, used_at", "Token đặt lại mật khẩu có hạn và một lần dùng."),
        ("email_verification_tokens", "id, token, user_id, expires_at, used, created_at, used_at", "Token xác thực địa chỉ email."),
    ]
    r.table(["Bảng", "Trường tiêu biểu", "Ý nghĩa/ràng buộc"], data_dictionary, [3.2, 8.0, 5.0], 8.5, "Từ điển dữ liệu mức bảng")

    r.heading("4.7. Thiết kế bảo mật", 2)
    security = [
        ("Mật khẩu", "Spring PasswordEncoder mã hóa trước khi lưu; không trả password trong response."),
        ("JWT", "Token có chữ ký, chứa thông tin nhận diện/role cần thiết và thời điểm hết hạn."),
        ("Phân quyền", "Spring Security bảo vệ endpoint; frontend ẩn chức năng chỉ là hỗ trợ trải nghiệm, không thay thế kiểm tra backend."),
        ("Reset/xác thực email", "Token ngẫu nhiên, duy nhất, có thời hạn và cờ used."),
        ("OAuth2", "Backend xác minh thông tin đăng nhập và client ID của Google trước khi tạo hoặc tìm tài khoản."),
        ("Webhook", "Kiểm tra API key, mã thanh toán, số tiền và transaction ID."),
        ("Secret", "DB password, JWT secret, OAuth secret, Groq key, SMTP password và webhook key nằm trong biến môi trường."),
        ("CORS/HTTPS", "Chỉ cho phép origin được cấu hình; bản triển khai dùng HTTPS của nền tảng."),
    ]
    r.table(["Hạng mục", "Thiết kế"], security, [4.0, 12.2], 10.2, "Các lớp bảo vệ chính")

    r.heading("4.8. Những vấn đề bảo mật còn tồn tại", 2)
    r.paragraph(
        "Qua kiểm tra mã nguồn, nhóm em nhận thấy hệ thống đã phân quyền theo vai trò nhưng việc kiểm tra người sở hữu dữ liệu chưa đồng đều. Một số API nhận userId từ đường dẫn hoặc nội dung yêu cầu mà chưa bắt buộc so sánh với userId trong JWT. API câu hỏi cuối khóa cũng đang trả cả đáp án để frontend tự tính điểm. Cách làm này đáp ứng được bản trình diễn, nhưng cần sửa trước khi dùng cho một kỳ kiểm tra chính thức."
    )
    security_gaps = [
        ("IDOR ở hồ sơ/tiến độ/assessment", "Người dùng đã đăng nhập có thể thay userId trong request", "Lấy userId từ AuthenticationPrincipal; chỉ ADMIN được chỉ định user khác."),
        ("Điểm do trình duyệt gửi", "Người dùng có thể sửa giá trị marks trước khi gửi", "Frontend chỉ gửi mã câu hỏi và lựa chọn; backend tự lấy đáp án và chấm."),
        ("Đáp án lộ trong API", "Response questions hiện có trường answer", "Dùng QuestionViewDTO không có answer; chỉ trả đáp án sau khi nộp nếu cần."),
        ("Token ở localStorage", "Rủi ro khi trang có XSS", "Cân nhắc HttpOnly/Secure/SameSite cookie và CSP."),
        ("Chưa giới hạn tần suất", "Login, reset, AI có thể bị gọi nhiều lần", "Bổ sung rate limiting theo IP/tài khoản và log cảnh báo."),
        ("Webhook transactionId rỗng", "Khó chống trùng nếu phía gửi thiếu mã", "Từ chối payload thiếu định danh giao dịch và kiểm tra duy nhất trước cập nhật."),
    ]
    r.table(["Vấn đề", "Rủi ro", "Cách khắc phục"], security_gaps, [4.6, 5.2, 6.4], 9.1, "Các điểm bảo mật cần hoàn thiện")

    r.heading("4.9. Thiết kế xử lý lỗi", 2)
    r.paragraph(
        "Lỗi được xử lý ở cả hai phía. Backend trả mã HTTP và thông báo phù hợp cho dữ liệu không hợp lệ, không đủ quyền, không tìm thấy và lỗi tích hợp. Frontend bao bọc lời gọi API, hiển thị loading/toast hoặc trang trạng thái thay vì truy cập ngay vào dữ liệu chưa tồn tại. Cách xử lý này đặc biệt quan trọng với lỗi từng gặp ở trang hồ sơ khi bản ghi learning chưa có course, và lỗi route /login trên Render khi cấu hình SPA rewrite chưa đúng."
    )


def add_chapter_5(r: ReportBuilder):
    r.chapter(5, "Cài đặt và tích hợp")
    r.heading("5.1. Công nghệ sử dụng", 2)
    technologies = [
        ("Frontend", "ReactJS", "Xây dựng SPA theo component; điều hướng bằng React Router; gọi API qua Axios."),
        ("Backend", "Spring Boot", "REST API, Dependency Injection, validation, transaction và cấu hình môi trường."),
        ("Security", "Spring Security + JWT", "Xác thực request và phân quyền ADMIN/USER."),
        ("Data access", "Spring Data JPA", "Repository và ánh xạ entity PostgreSQL."),
        ("Database", "Supabase PostgreSQL", "Cơ sở dữ liệu quan hệ dùng cho local và deploy."),
        ("Cache", "Caffeine", "Cache danh mục khóa học và danh sách bài để giảm request lặp."),
        ("AI", "Groq API", "Mô hình mặc định llama-3.3-70b-versatile cho hỏi đáp."),
        ("Video", "YouTube", "Mỗi bài lưu URL và phát bằng trình nhúng."),
        ("Email/OAuth", "Gmail SMTP + Google OAuth2", "Xác thực email, reset mật khẩu và đăng nhập Google."),
        ("Payment", "VietQR + SePay webhook", "Tạo QR chuyển khoản và xác nhận giao dịch."),
        ("Deployment", "Render", "Triển khai frontend và backend; biến môi trường quản lý trên dashboard."),
    ]
    r.table(["Nhóm", "Công nghệ", "Vai trò"], technologies, [3.0, 4.7, 9.5], 9.7, "Công nghệ sử dụng")

    r.heading("5.2. Cài đặt frontend", 2)
    r.paragraph(
        "Frontend được chia theo pages, components và api services. Các route công khai gồm trang chủ, danh mục, chi tiết, đăng nhập, đăng ký, xác thực email và quên mật khẩu. Route học viên gồm Lớp học của tôi, không gian học, assessment, certificate và profile. Route quản trị gồm dashboard, quản lý khóa học, người dùng, hiệu suất và câu hỏi."
    )
    r.paragraph(
        "Dữ liệu từ backend không được giả định luôn tồn tại. Các trang cần kiểm tra trạng thái loading, mảng rỗng và quan hệ thiếu trước khi render. Sau sự cố profile đọc course_name từ một course undefined, nhóm điều chỉnh cách ánh xạ dữ liệu theo hướng kiểm tra an toàn và bỏ qua bản ghi không hợp lệ thay vì làm hỏng toàn trang."
    )

    r.heading("5.3. Cài đặt backend", 2)
    r.paragraph(
        "Backend dùng cấu trúc package controller, service, repository, entity, dto, config và security. Các controller công khai hợp lý được cho phép qua Spring Security; endpoint quản trị yêu cầu JWT với quyền ADMIN. Nghiệp vụ dài như thanh toán, tiến độ, reset mật khẩu và AI nằm trong service để dễ kiểm tra và tránh controller phình to."
    )
    endpoints = [
        ("POST /api/auth/register", "Công khai", "Tạo tài khoản và gửi xác thực"),
        ("POST /api/auth/login", "Công khai", "Đăng nhập, trả JWT"),
        ("POST /api/auth/google", "Công khai", "Đăng nhập Google"),
        ("POST /api/auth/forgot-password", "Công khai", "Gửi email reset"),
        ("POST /api/auth/reset-password", "Công khai", "Đặt mật khẩu mới"),
        ("GET /api/courses", "Công khai", "Danh sách khóa học"),
        ("GET /api/courses/{id}", "Công khai", "Chi tiết khóa học"),
        ("GET /api/courses/{id}/lessons", "Theo cấu hình", "Danh sách chương/bài"),
        ("PUT /api/lesson-progress/update", "USER", "Lưu tiến độ bài"),
        ("GET /api/questions/course/{courseId}", "USER", "Câu hỏi cuối khóa"),
        ("POST /api/assessments/add/{userId}/{courseId}", "USER", "Lưu điểm"),
        ("POST /api/payments/course", "USER", "Tạo yêu cầu thanh toán"),
        ("POST /api/payments/sepay-webhook", "Webhook key", "Nhận giao dịch SePay"),
        ("POST /api/ai-chat", "Theo cấu hình", "Gửi câu hỏi tới Groq"),
        ("POST/PUT/DELETE /api/courses...", "ADMIN", "Quản trị khóa học/bài"),
        ("GET/PUT/DELETE /api/users...", "ADMIN/Owner", "Quản lý người dùng/hồ sơ"),
    ]
    r.table(["Endpoint tiêu biểu", "Quyền", "Chức năng"], endpoints, [7.0, 3.0, 7.2], 9.0, "Danh mục API tiêu biểu")

    r.heading("5.4. Theo dõi tiến độ 90%", 2)
    r.paragraph(
        "ReactPlayer/YouTube player phát video và định kỳ cung cấp playedTime. Frontend gửi mốc này cùng duration tới backend. Dịch vụ tiến độ lấy bản ghi theo userId và lessonId, sau đó chỉ cập nhật nếu mốc mới lớn hơn mốc cũ. Tỷ lệ được tính từ playedTime/duration và completed chuyển thành true khi tỷ lệ đạt 0,9. Một khi completed đã true, trạng thái không bị hạ xuống khi người dùng tua lùi."
    )
    r.note(
        "Lý do chọn 90%",
        "Video thường có đoạn kết, khoảng im lặng hoặc chênh lệch nhỏ khi trình phát báo thời lượng. Ngưỡng 90% phản ánh người học đã xem gần trọn nội dung nhưng không buộc phải phát đến đúng giây cuối.",
        color=PALE_TEAL,
        edge=TEAL,
    )

    r.heading("5.5. Quiz từng bài và bài kiểm tra cuối khóa", 2)
    r.paragraph(
        "Mỗi CourseLesson lưu một câu hỏi trắc nghiệm, bốn lựa chọn, đáp án và một câu tự luận. Câu hỏi từng bài phục vụ ôn tập ngay sau khi xem video. Câu tự luận hiện chưa được AI hoặc giảng viên chấm tự động; mục tiêu là buộc người học diễn đạt lại nội dung bằng lời của mình. Bài kiểm tra cuối khóa dùng bảng questions riêng, mỗi khóa học mẫu có 5 câu. Trong phiên bản hiện tại, frontend so sánh đáp án nhận từ API, tính phần trăm rồi gửi marks để backend lưu kết quả tốt nhất. Đây là luồng có thể trình diễn nhưng cần chuyển việc chấm hoàn toàn về backend trước khi sử dụng cho đánh giá chính thức."
    )

    r.heading("5.6. Chatbot AI", 2)
    r.paragraph(
        "Chatbot được đặt dưới dạng widget để người học có thể hỏi khi đang xem trang chủ, khóa học hoặc bài học. Công dụng chính là giải thích khái niệm lập trình, gợi ý cách sửa lỗi, đưa ví dụ ngắn và hướng dẫn sử dụng các chức năng của LMS. Người dùng hỏi bằng ngôn ngữ tự nhiên; frontend gửi nội dung cùng một phần lịch sử hội thoại tới backend; backend bổ sung chỉ dẫn hệ thống rồi gọi Groq."
    )
    r.table(
        ["Cấu hình/giới hạn", "Giá trị đang áp dụng", "Mục đích"],
        [
            ("Mô hình mặc định", "llama-3.3-70b-versatile", "Sinh câu trả lời kỹ thuật"),
            ("Độ dài câu hỏi", "Tối đa 2.500 ký tự", "Tránh request quá lớn hoặc lạm dụng"),
            ("Lịch sử", "Tối đa 8 tin nhắn gần nhất", "Giữ ngữ cảnh vừa đủ"),
            ("Độ dài mỗi tin lịch sử", "Tối đa 1.200 ký tự", "Khống chế kích thước prompt"),
            ("Temperature", "0,35", "Ưu tiên câu trả lời ổn định"),
            ("Max tokens", "900", "Giới hạn độ dài phản hồi"),
            ("Phạm vi", "Lập trình và hướng dẫn LMS", "Giảm câu hỏi không liên quan"),
        ],
        [4.3, 4.8, 8.1],
        9.8,
        "Cấu hình chatbot AI",
    )
    r.paragraph(
        "Cần hiểu đúng nguồn của câu trả lời: chatbot dựa trên kiến thức của mô hình Groq và nội dung hội thoại được gửi trong request. Hệ thống hiện chưa lấy giáo trình trong PostgreSQL, chưa đọc PDF/video và chưa tìm kiếm nội dung khóa học trước khi trả lời. Vì vậy system prompt chỉ giới hạn chủ đề ở mức hướng dẫn, không biến mô hình thành nguồn kiến thức tuyệt đối của riêng CodePath. Giao diện cần nhắc người học kiểm tra lại mã và tài liệu chính thức khi câu trả lời ảnh hưởng đến bài làm."
    )

    r.heading("5.7. Thanh toán", 2)
    r.paragraph(
        "Khi học viên chọn mua khóa học, backend tạo CoursePayment ở trạng thái PENDING, sinh paymentCode bắt đầu bằng LMS và trả URL VietQR. Sau khi người dùng chuyển khoản, SePay gọi webhook. Backend xác thực khóa webhook, tìm mã trong nội dung giao dịch, kiểm tra số tiền và chống xử lý trùng bằng sepayTransactionId. Chỉ khi hợp lệ, payment mới chuyển PAID và bản ghi Learning được tạo."
    )
    r.paragraph(
        "Trong môi trường Render miễn phí, webhook có thể hết thời gian chờ nếu backend đang tạm ngủ và phải khởi động lại. Hướng xử lý là dùng dịch vụ luôn hoạt động, kiểm tra trạng thái định kỳ, tối ưu kết nối cơ sở dữ liệu và cho phép SePay gửi lại thông báo. Backend vẫn phải xử lý lặp an toàn, vì cùng một giao dịch có thể được gửi nhiều lần."
    )

    r.heading("5.8. Chứng chỉ PDF", 2)
    r.paragraph(
        "Trang chứng chỉ lấy dữ liệu học viên, khóa học, điểm và mã chứng chỉ rồi hiển thị theo mẫu CodePath. Khi tải xuống, vùng chứng chỉ được chụp bằng html2canvas và đưa vào jsPDF. Lỗi nội dung trắng hoặc chỉ còn các thanh màu có thể xảy ra khi font, ảnh ngoài miền, gradient hoặc phần tử chưa render xong. Phiên bản hiện tại dùng tên CodePath thống nhất, chờ dữ liệu trước khi xuất và ưu tiên các thành phần có thể được canvas ghi nhận."
    )

    r.heading("5.9. Tối ưu thời gian phản hồi của backend", 2)
    r.paragraph(
        "Đối với danh mục và bài học, dữ liệu được đọc nhiều nhưng thay đổi ít. Backend sử dụng Caffeine để lưu tạm kết quả của các truy vấn lặp và làm mới dữ liệu sau thao tác quản trị. HikariCP được cấu hình phù hợp với Supabase Session Pooler để tránh tạo quá nhiều kết nối. Các biện pháp này giúp những lần truy cập sau nhanh hơn, nhưng không loại bỏ hoàn toàn thời gian khởi động lại của gói Render miễn phí."
    )


def add_chapter_6(r: ReportBuilder):
    r.chapter(6, "Kiểm thử và đánh giá chất lượng")
    r.heading("6.1. Mục tiêu kiểm thử", 2)
    r.paragraph(
        "Việc kiểm thử tập trung vào các luồng có rủi ro cao như xác thực, phân quyền, dữ liệu khóa học, quan hệ chương–bài, tiến độ 90%, bài kiểm tra và thanh toán. Nhóm kết hợp ba cách: kiểm tra nhanh API trên backend cục bộ, kiểm tra giao diện bằng trình duyệt và đọc lại mã nguồn, cấu hình theo từng yêu cầu."
    )
    r.heading("6.2. Môi trường kiểm thử", 2)
    r.table(
        ["Thành phần", "Môi trường"],
        [
            ("Hệ điều hành", "Windows, PowerShell"),
            ("Frontend", "React development server tại localhost:3000"),
            ("Backend", "Spring Boot tại localhost:8080"),
            ("Cơ sở dữ liệu", "Supabase PostgreSQL qua Session Pooler"),
            ("Trình duyệt", "Microsoft Edge/Chromium"),
            ("Dữ liệu quan sát", "6 khóa học, 8 người dùng, 12 bản ghi learning; khóa đầu có 4 bài và 5 câu cuối khóa"),
            ("Thời điểm đối chiếu", "25/07/2026"),
        ],
        [4.3, 11.9],
        10.5,
        "Môi trường kiểm thử báo cáo",
    )

    r.heading("6.3. Kết quả kiểm tra nhanh API", 2)
    smoke = [
        ("TC-S01", "Đăng nhập tài khoản admin hợp lệ", "POST /api/auth/login", "Nhận JWT và dữ liệu tài khoản", "Đạt"),
        ("TC-S02", "Lấy danh sách khóa học", "GET /api/courses", "HTTP thành công, 6 khóa học", "Đạt"),
        ("TC-S03", "Lấy bài của khóa học đầu", "GET /api/courses/{id}/lessons", "HTTP thành công, 4 bài", "Đạt"),
        ("TC-S04", "Lấy danh sách người dùng bằng admin", "GET /api/users", "HTTP thành công, 8 người dùng", "Đạt"),
        ("TC-S05", "Lấy danh sách ghi danh", "GET /api/learning", "HTTP thành công, 12 bản ghi", "Đạt"),
        ("TC-S06", "Lấy câu hỏi cuối khóa", "GET /api/questions/course/{id}", "HTTP thành công, 5 câu", "Đạt"),
        ("TC-S07", "Đăng nhập sai mật khẩu", "POST /api/auth/login", "Bị từ chối, không cấp JWT", "Đạt"),
    ]
    r.table(["Mã", "Kịch bản", "Thao tác", "Kết quả thực tế", "TT"], smoke, [2.0, 4.8, 4.8, 4.3, 1.2], 8.6, "Kết quả kiểm tra nhanh API")
    r.figure(r.diagrams["test_chart"], "Tổng hợp phạm vi kiểm thử")

    r.heading("6.4. Kịch bản kiểm tra chức năng", 2)
    tests = [
        ("TC-01", "Mở trang chủ", "Giao diện CodePath, điều hướng và khóa học hiển thị", "Kiểm tra UI", "Đạt"),
        ("TC-02", "Tìm/lọc khóa học", "Danh sách phản ánh từ khóa và bộ lọc", "Kiểm tra UI/mã", "Đạt"),
        ("TC-03", "Đăng nhập hợp lệ", "Điều hướng đúng vai trò", "API + UI", "Đạt"),
        ("TC-04", "Đăng nhập không hợp lệ", "Thông báo lỗi, không có token", "API", "Đạt"),
        ("TC-05", "Mở trang quản trị khi là ADMIN", "Có danh sách khóa học/người dùng", "UI + API", "Đạt"),
        ("TC-06", "Người thường gọi API CRUD khóa học/câu hỏi", "Backend từ chối theo role", "Đối chiếu security", "Đạt theo thiết kế"),
        ("TC-07", "Mở Lớp học của tôi", "Hiển thị khóa đã ghi danh và tiến độ", "Kiểm tra UI", "Đạt"),
        ("TC-08", "Mở không gian học", "Bài được nhóm theo chương đúng thứ tự", "UI + API", "Đạt"),
        ("TC-09", "Xem dưới 90% video", "Chưa completed", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-10", "Xem từ 90% video", "completed = true", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-11", "Gửi mốc thấp hơn mốc cũ", "Không làm giảm playedTime", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-12", "Mở bài kiểm tra cuối khóa", "Hiển thị 5 câu của đúng khóa", "UI + API", "Đạt"),
        ("TC-13", "Nộp bài chưa chọn đủ", "Không ghi kết quả không hợp lệ", "Đối chiếu UI", "Đạt theo thiết kế"),
        ("TC-14", "Làm lại assessment", "Backend giữ marks tốt nhất", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-15", "Mở profile có learning thiếu course", "Không phát sinh lỗi course_name undefined", "Kiểm tra mã sửa lỗi", "Đạt"),
        ("TC-16", "Mở chatbot", "Widget nhận câu hỏi và hiển thị hội thoại", "Kiểm tra UI", "Đạt"),
        ("TC-17", "Gửi câu hỏi quá 2.500 ký tự", "Backend từ chối/chuẩn hóa lỗi", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-18", "Webhook sai API key", "Không cập nhật PAID", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-19", "Webhook đúng mã/số tiền", "PAID và tạo Learning một lần", "Đối chiếu service", "Đạt theo thiết kế"),
        ("TC-20", "Tải chứng chỉ", "Tệp PDF mở được, có tên/khóa/điểm/mã", "Kiểm tra UI", "Cần kiểm tra lại sau mỗi thay đổi CSS"),
    ]
    r.table(["Mã", "Kịch bản", "Kết quả mong đợi", "Cách kiểm tra", "Kết quả"], tests, [1.7, 4.2, 5.1, 3.0, 2.2], 8.0, "Ma trận kiểm tra chức năng")

    r.heading("6.5. Các lỗi tiêu biểu và cách khắc phục", 2)
    defects = [
        ("Trang /login trên Render trả Not Found sau đăng xuất", "Static host chưa rewrite mọi route SPA về index.html", "Cấu hình rewrite/fallback và điều hướng frontend đúng base URL."),
        ("Profile lỗi course_name undefined", "Một bản ghi learning thiếu quan hệ course hoặc dữ liệu tải chưa xong", "Kiểm tra optional/null trước map và chỉ render bản ghi hợp lệ."),
        ("Quiz cuối khóa hiển thị 0/0", "Khóa học chưa có dữ liệu questions", "Bổ sung 5 câu cho mỗi khóa học mẫu và kiểm tra endpoint theo courseId."),
        ("PDF chỉ có khối màu, thiếu chữ", "Canvas chụp khi font/ảnh chưa sẵn sàng hoặc CSS không tương thích", "Chờ document.fonts.ready, dùng asset cùng miền và CSS đơn giản cho vùng xuất."),
        ("Webhook SePay hết thời gian chờ", "Backend Render khởi động lại hoặc kết nối cơ sở dữ liệu chậm", "Tối ưu pool/bộ nhớ đệm, hỗ trợ gửi lại an toàn và cân nhắc dịch vụ luôn hoạt động."),
        ("Giao diện dùng tên CodeLearn/EduVerse", "Thương hiệu cũ còn sót trong component/asset", "Đồng bộ tên và nội dung hiển thị thành CodePath."),
        ("Mô tả Jira rộng hơn chức năng", "Story ban đầu giả định S3/Instructor/Section riêng", "Sửa mô tả theo YouTube, ADMIN/USER và Chapter trong CourseLesson."),
    ]
    r.table(["Lỗi", "Nguyên nhân", "Cách xử lý"], defects, [5.0, 5.2, 6.0], 9.2, "Lỗi phát hiện trong quá trình hoàn thiện")

    r.heading("6.6. Đánh giá chất lượng", 2)
    r.paragraph(
        "Kết quả kiểm tra nhanh cho thấy các API nền tảng hoạt động với dữ liệu cục bộ. Các giao diện chính cũng đã được nhóm chạy và kiểm tra trực tiếp. Hệ thống có phạm vi nghiệp vụ tương đối đầy đủ và đã tích hợp một số dịch vụ bên ngoài. Tuy nhiên, kiểm thử tự động chưa bao phủ sâu phần thanh toán, AI và email; việc kiểm tra quyền sở hữu dữ liệu chưa đồng đều; phần chấm bài cuối khóa còn nhận điểm do frontend tính. Vì vậy sản phẩm hiện phù hợp với phạm vi đồ án và trình diễn, nhưng vẫn cần hoàn thiện trước khi đưa vào sử dụng thực tế."
    )

    r.heading("6.7. Ma trận truy vết yêu cầu", 2)
    r.paragraph(
        "Ma trận truy vết giúp nhóm kiểm tra mỗi yêu cầu chức năng đã được liên kết với ca sử dụng, thành phần cài đặt và kết quả kiểm thử tương ứng. Những mục hiện mới được kiểm tra qua mã nguồn cần được bổ sung kiểm thử tích hợp tự động ở phiên bản tiếp theo."
    )
    traceability = [
        ("FR-01", "UC-01", "AuthController, EmailVerificationService", "Đăng ký/xác thực email", "Đối chiếu mã"),
        ("FR-02", "UC-02", "Spring Security, JwtUtils, AuthController", "TC-S01, TC-S07, TC-03/04", "Đạt"),
        ("FR-03", "UC-03", "PasswordResetService", "Reset token hết hạn/một lần", "Đối chiếu mã"),
        ("FR-04", "UC-04", "CourseController, Courses.jsx", "TC-S02, TC-01/02", "Đạt"),
        ("FR-05", "UC-05", "PaymentService, LearningService", "TC-18/19", "Đối chiếu mã"),
        ("FR-06", "UC-06", "CourseLessonService, course.jsx", "TC-S03, TC-08", "Đạt"),
        ("FR-07", "UC-06", "LessonProgressService", "TC-09/10/11", "Đối chiếu mã"),
        ("FR-08", "UC-07", "CourseLesson, LessonProgress", "Câu hỏi từng bài", "Đối chiếu UI/mã"),
        ("FR-09", "UC-08", "QuestionController, AssessmentService", "TC-S06, TC-12/13/14", "Đạt luồng hiện tại"),
        ("FR-10", "UC-09", "Certificate page, html2canvas, jsPDF", "TC-20", "Cần hồi quy khi đổi CSS"),
        ("FR-11", "UC-10", "AiChatService, ChatWidget", "TC-16/17", "Đạt giao diện; đã kiểm tra mã"),
        ("FR-12", "—", "DiscussionController, FeedbackController", "API thảo luận/phản hồi", "Đối chiếu mã"),
        ("FR-13", "UC-11", "Course/Lesson/Question controllers", "TC-05/06", "Đạt"),
        ("FR-14", "UC-12", "UserController, UserService", "TC-S04, TC-05", "Đạt danh sách; cần ownership"),
        ("FR-15", "—", "UserController, Profile page", "TC-15", "Đạt giao diện"),
    ]
    r.table(
        ["Yêu cầu", "Use case", "Thành phần", "Bằng chứng", "Trạng thái"],
        traceability,
        [1.7, 1.8, 5.2, 4.6, 2.9],
        8.1,
        "Ma trận truy vết yêu cầu – cài đặt – kiểm thử",
    )


def add_chapter_7(r: ReportBuilder):
    r.chapter(7, "Kết quả giao diện và vận hành")
    r.heading("7.1. Trang chủ và danh mục", 2)
    r.figure(SCREENSHOTS / "01-trang-chu.png", "Trang chủ CodePath LMS")
    r.paragraph(
        "Trang chủ giới thiệu ngắn gọn sản phẩm và đưa người dùng trực tiếp tới khóa học. Nhóm đã bỏ các thẻ kỹ thuật mang tính trình diễn như danh sách database/JWT ở giao diện công khai để trang tự nhiên hơn, tập trung vào nhu cầu học tập thay vì mô tả công nghệ nội bộ."
    )
    r.figure(SCREENSHOTS / "02-danh-sach-khoa-hoc.png", "Danh mục khóa học và bộ lọc")
    r.paragraph(
        "Danh mục hiển thị 6 khóa học mẫu, hỗ trợ tìm theo tên và lọc theo danh mục, cấp độ. Bộ lọc hiện xử lý ở frontend sau khi tải danh sách. Với lượng dữ liệu lớn, nhóm sẽ chuyển tìm kiếm/phân trang sang backend."
    )

    r.heading("7.2. Xác thực và hồ sơ", 2)
    r.figure(SCREENSHOTS / "03-dang-nhap.png", "Màn hình đăng nhập")
    r.figure(SCREENSHOTS / "10-ho-so-hoc-vien.png", "Hồ sơ học viên và kết quả học tập")
    r.paragraph(
        "Màn hình đăng nhập hỗ trợ email/mật khẩu, liên kết quên mật khẩu và đăng nhập Google. Hồ sơ tổng hợp thông tin cá nhân, khóa đã học và kết quả. Các thành phần đọc dữ liệu quan hệ được kiểm tra null để tránh lỗi khi bản ghi cũ không còn course."
    )

    r.heading("7.3. Giao diện quản trị", 2)
    r.figure(SCREENSHOTS / "05-quan-ly-khoa-hoc.png", "Trang quản lý khóa học")
    r.figure(SCREENSHOTS / "06-quan-ly-nguoi-dung.png", "Trang quản lý người dùng")
    r.paragraph(
        "Dashboard cho phép quản trị viên thao tác trực tiếp trên danh sách khóa học, mở modal quản lý bài và quản lý tài khoản. Form bài học có trường chương, thứ tự chương, thứ tự bài, URL YouTube, tài liệu, source code, câu hỏi trắc nghiệm và tự luận."
    )

    r.heading("7.4. Không gian học tập", 2)
    r.figure(SCREENSHOTS / "07-lop-hoc-cua-toi.png", "Danh sách khóa học đã ghi danh")
    r.figure(SCREENSHOTS / "08-chi-tiet-bai-hoc.png", "Không gian học theo chương và bài")
    r.paragraph(
        "Lớp học của tôi hiển thị tiến độ của từng khóa. Trong không gian học, bên trái là video, bên phải là cấu trúc chương/bài để người dùng chuyển nhanh. Sau phần video là tài liệu, source code và câu hỏi ôn tập nếu quản trị viên đã nhập."
    )

    r.heading("7.5. Chatbot và bài kiểm tra", 2)
    r.figure(SCREENSHOTS / "09-chatbot-ai.png", "Chatbot AI hỗ trợ học tập")
    r.figure(SCREENSHOTS / "11-bai-kiem-tra-cuoi-khoa.png", "Bài kiểm tra cuối khóa gồm 5 câu")
    r.paragraph(
        "Chatbot nằm ở góc màn hình để không làm gián đoạn nội dung chính. Bài kiểm tra cuối khóa hiển thị tiến độ số câu đã chọn, cho phép đặt lại và nộp bài. Kết quả được dùng trong hồ sơ và chứng chỉ."
    )

    r.heading("7.6. Triển khai hệ thống", 2)
    r.figure(r.diagrams["deployment"], "Sơ đồ triển khai CodePath LMS")
    r.paragraph(
        "Khi chạy local, frontend và backend khởi động độc lập, kết nối tới Supabase qua biến môi trường. Khi deploy, frontend và backend là hai dịch vụ trên Render; frontend gọi URL backend công khai. Supabase chạy ở khu vực được chọn và kết nối qua pooler. Các dịch vụ Groq, Google và SePay chỉ hoạt động khi biến môi trường tương ứng được cấu hình đúng."
    )
    r.table(
        ["Nhóm biến", "Tên biến tiêu biểu", "Quy tắc"],
        [
            ("Database", "DB_URL, DB_USERNAME, DB_PASSWORD", "Chỉ cấu hình ở backend/Render; không commit giá trị."),
            ("JWT", "JWT_SECRET, JWT_EXPIRATION", "Secret đủ dài và khác giữa môi trường."),
            ("Frontend URL/CORS", "FRONTEND_URL, CORS_ALLOWED_ORIGINS", "Khai báo đúng URL local và deploy."),
            ("Google/Gmail", "GOOGLE_CLIENT_ID, MAIL_USERNAME, MAIL_PASSWORD", "Dùng credential riêng cho ứng dụng."),
            ("AI", "GROQ_API_KEY, GROQ_MODEL", "API key chỉ ở backend."),
            ("Payment", "SEPAY_WEBHOOK_API_KEY, BANK_..., SEPAY_...", "Không hiển thị khóa webhook trên frontend."),
        ],
        [3.3, 6.1, 6.8],
        9.5,
        "Nhóm biến môi trường",
    )


def add_chapter_8(r: ReportBuilder):
    r.chapter(8, "Đánh giá, kết luận và hướng phát triển")
    r.heading("8.1. Kết quả đạt được", 2)
    for item in [
        "Hoàn thiện một ứng dụng LMS gồm cả frontend và backend, có thể chạy cục bộ và triển khai trực tuyến.",
        "Tổ chức khóa học đúng hướng Chương → Bài, mỗi bài có YouTube, câu hỏi trắc nghiệm và tự luận.",
        "Ghi nhận tiến độ theo mốc xem lớn nhất và quy tắc hoàn thành 90%.",
        "Có bài kiểm tra cuối khóa, lưu kết quả, hồ sơ và chứng chỉ PDF.",
        "Có xác thực JWT, Google OAuth2, email verification, reset mật khẩu và phân quyền.",
        "Có dashboard quản trị, thảo luận, phản hồi, chatbot Groq và thanh toán SePay.",
        "Có quy trình Jira/Scrum, tài liệu thiết kế, test case, báo cáo và ảnh giao diện của các chức năng chính.",
    ]:
        r.bullet(item)

    r.heading("8.2. Điểm mạnh", 2)
    r.paragraph(
        "Điểm mạnh của đề tài là tính liên kết giữa các chức năng. Người học không chỉ xem một trang danh mục mà có thể đi qua toàn bộ luồng từ tài khoản, ghi danh, học, tiến độ, đánh giá đến chứng chỉ. Phần quản trị sử dụng cùng dữ liệu và API với giao diện học viên. Các lỗi phát sinh khi deploy hoặc khi dữ liệu thiếu đã được dùng để điều chỉnh cả mã nguồn lẫn backlog, thể hiện đúng tinh thần phát triển lặp."
    )

    r.heading("8.3. Hạn chế", 2)
    limitations = [
        "Chưa có vai trò Instructor và quy trình duyệt/publish nội dung riêng.",
        "Tìm kiếm, lọc và phân trang danh mục hiện chủ yếu ở frontend.",
        "Câu tự luận chưa có quy trình lưu bài, chấm điểm và phản hồi của giảng viên.",
        "Bài lập trình chưa chạy trong môi trường sandbox; chưa có chấm mã tự động.",
        "Chatbot không truy xuất kho tri thức riêng nên có thể trả lời thiếu hoặc sai.",
        "Thanh toán mới ở mức tích hợp thử nghiệm, cần kiểm thử bảo mật và đối soát sâu hơn.",
        "Test tự động còn ít; chưa có CI đầy đủ cho frontend, backend và migration.",
        "Render miễn phí có thể phải khởi động lại sau khi tạm ngủ nên lần truy cập đầu chưa ổn định.",
        "Một số API dùng userId do frontend gửi mà chưa so sánh với danh tính trong JWT; bài assessment còn trả đáp án và nhận marks do frontend tính.",
    ]
    for item in limitations:
        r.bullet(item)

    r.heading("8.4. Hướng phát triển", 2)
    future = [
        ("Gần hạn", "Bổ sung pagination/filter backend; tăng integration test; hoàn thiện SPA rewrite, error boundary và trạng thái tải."),
        ("Nội dung", "Tách Course → Section/Chapter → Lesson thành entity riêng nếu cần quản lý phức tạp; thêm kéo thả sắp xếp."),
        ("Giảng dạy", "Thêm Instructor, quy trình draft/publish, giao bài tự luận và chấm phản hồi."),
        ("Lập trình", "Tích hợp Monaco/CodeMirror và sandbox chấm code theo test case."),
        ("AI", "Xây dựng RAG từ nội dung khóa học, tài liệu PDF và FAQ; hiển thị nguồn trích dẫn; đánh giá chất lượng câu trả lời."),
        ("Đánh giá", "Chấm đáp án hoàn toàn ở backend; không trả answer trong API; ngân hàng câu hỏi lớn hơn, đảo câu/đáp án, giới hạn thời gian và phân tích câu hỏi."),
        ("Vận hành", "CI/CD, migration versioned, monitoring, backup; dùng instance luôn hoạt động cho webhook."),
        ("Sản phẩm", "Thông báo, bookmark, ghi chú theo timestamp, mobile PWA và dashboard phân tích học tập."),
    ]
    r.table(["Mức", "Hướng phát triển"], future, [3.3, 12.9], 10.2, "Lộ trình phát triển đề xuất")

    r.heading("8.5. Bài học kinh nghiệm", 2)
    r.paragraph(
        "Qua đồ án, nhóm em nhận thấy việc viết được code chỉ là một phần của dự án. Mô tả yêu cầu phải khớp với sản phẩm; dữ liệu mẫu phải đủ để kiểm tra; dịch vụ bên ngoài cần tính đến lỗi mạng và thời gian chờ; giao diện phải xử lý được trường hợp dữ liệu thiếu; còn một công việc chỉ nên chuyển sang Done khi đã có kết quả kiểm tra. Việc quản lý khóa bí mật, cấu trúc dữ liệu và môi trường triển khai cũng quan trọng như các chức năng nhìn thấy trên màn hình."
    )
    r.paragraph(
        "Nhóm cũng rút ra rằng nên hoàn thiện từng luồng chức năng từ đầu đến cuối. Ví dụ, với tiến độ học, nhóm không chỉ tạo bảng progress mà còn phải kết nối trình phát video, API, cơ sở dữ liệu và thanh tiến độ trên giao diện. Khi toàn bộ luồng chạy được, nhóm mới có cơ sở kiểm thử và tiếp tục mở rộng. Cách làm này giúp hạn chế tình trạng đã viết mã nhưng chức năng chưa thể sử dụng."
    )

    r.heading("8.6. Kết luận", 2)
    r.paragraph(
        "CodePath LMS đã đáp ứng mục tiêu cốt lõi của đề tài: xây dựng website quản lý khóa học lập trình có xác thực, phân quyền, quản lý nội dung, học theo chương–bài, theo dõi tiến độ, kiểm tra và chứng chỉ. Sản phẩm có đủ dữ liệu và giao diện để trình diễn, đồng thời thể hiện quá trình phân tích, thiết kế, lập trình, kiểm thử và triển khai của một đồ án Công nghệ phần mềm."
    )
    r.paragraph(
        "Nhóm em không xem phiên bản hiện tại là điểm kết thúc. Các hạn chế về Instructor, chấm tự luận, RAG, kiểm thử tự động và hạ tầng đã được xác định rõ để phát triển tiếp. Quan trọng nhất, báo cáo phản ánh đúng trạng thái hệ thống, giúp nhóm giải thích được các quyết định thiết kế và có cơ sở tiếp tục hoàn thiện sản phẩm."
    )


def add_references_and_appendices(r: ReportBuilder):
    r.chapter(9, "Tài liệu tham khảo")
    references = [
        ("[1]", "Ken Schwaber, Jeff Sutherland, The Scrum Guide, 2020.", "https://scrumguides.org/scrum-guide.html"),
        ("[2]", "M. Jones, J. Bradley, N. Sakimura, JSON Web Token (JWT), RFC 7519.", "https://www.rfc-editor.org/rfc/rfc7519"),
        ("[3]", "OWASP Foundation, Password Storage Cheat Sheet.", "https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html"),
        ("[4]", "Spring, Spring Boot Reference Documentation.", "https://docs.spring.io/spring-boot/index.html"),
        ("[5]", "Meta Open Source, React Documentation.", "https://react.dev/learn"),
        ("[6]", "PostgreSQL Global Development Group, PostgreSQL Documentation.", "https://www.postgresql.org/docs/"),
        ("[7]", "Supabase, Supabase Documentation.", "https://supabase.com/docs"),
        ("[8]", "Groq, Groq API Documentation.", "https://console.groq.com/docs/overview"),
        ("[9]", "YouTube, YouTube Embedded Players and Player Parameters.", "https://developers.google.com/youtube/player_parameters"),
        ("[10]", "Google, Google Identity Documentation.", "https://developers.google.com/identity"),
        ("[11]", "SePay, Tài liệu tích hợp webhook và thanh toán.", "https://sepay.vn/"),
        ("[12]", "Kho mã nguồn dự án CodePath LMS.", "https://github.com/huybitvvt/CNPM-IT2"),
    ]
    r.table(["STT", "Tài liệu", "Địa chỉ"], references, [1.4, 8.7, 6.1], 9.2)

    r.chapter(10, "Phụ lục")
    r.heading("10.1. Cấu trúc mã nguồn", 2)
    tree = [
        "Learning-Management-System/",
        "├── backend/",
        "│   ├── src/main/java/com/lms/dev/",
        "│   │   ├── config, controller, dto, entity, repository, security, service",
        "│   └── src/main/resources/application.yml",
        "├── frontend/",
        "│   ├── src/api, components, pages, styles",
        "│   └── public/",
        "├── docs/",
        "│   ├── sdd.md, testcases-report.md, jira-*.md",
        "│   └── bao-cao-assets/",
        "└── README.md",
    ]
    p = r.doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(1)
    for line in tree:
        rr = p.add_run(line + "\n")
        set_font(rr, "Consolas", 9.5, color=INK)

def build_report(diagrams):
    r = ReportBuilder(diagrams)
    add_cover(r)
    add_front_matter(r)
    add_chapter_1(r)
    add_chapter_2(r)
    add_chapter_3(r)
    add_chapter_4(r)
    add_chapter_5(r)
    add_chapter_6(r)
    add_chapter_7(r)
    add_chapter_8(r)
    add_references_and_appendices(r)
    r.save()
    return OUTPUT_DOCX


def main():
    diagrams = generate_diagrams()
    output = build_report(diagrams)
    print(output)


if __name__ == "__main__":
    main()
