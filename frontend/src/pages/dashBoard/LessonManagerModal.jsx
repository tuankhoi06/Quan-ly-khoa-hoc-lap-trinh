import { Modal, Form, Input, InputNumber, message } from "antd";
import { useEffect, useState } from "react";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import {
  faEdit,
  faPlus,
  faRotateRight,
  faTrash,
  faVideo,
} from "@fortawesome/free-solid-svg-icons";
import { adminService } from "../../api/admin.service";
import { mediaService, resolveMediaUrl } from "../../api/media.service";

const { TextArea } = Input;

function LessonManagerModal({ isOpen, onClose, course }) {
  const [form] = Form.useForm();
  const [lessons, setLessons] = useState([]);
  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [editingLesson, setEditingLesson] = useState(null);
  const [pdfUploading, setPdfUploading] = useState(false);
  const [pdfFileName, setPdfFileName] = useState("");
  const materialValue = Form.useWatch("materialUrl", form);

  const courseId = course?.course_id;

  const fetchLessons = async () => {
    if (!courseId) return;

    setLoading(true);
    const result = await adminService.getLessonsByCourse(courseId);
    if (result.success) {
      setLessons(result.data || []);
    } else {
      message.error("Không thể tải danh sách bài học");
    }
    setLoading(false);
  };

  useEffect(() => {
    if (isOpen) {
      setEditingLesson(null);
      form.resetFields();
      fetchLessons();
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [isOpen, courseId]);

  const resetForm = () => {
    setEditingLesson(null);
    setPdfFileName("");
    form.resetFields();
    form.setFieldsValue({
      lessonOrder: lessons.length + 1,
      chapterOrder: 1,
      chapterTitle: "Chương 1",
      sourceName: "YouTube",
    });
  };

  const handleEdit = (lesson) => {
    setEditingLesson(lesson);
    setPdfFileName("");
    form.setFieldsValue({
      title: lesson.title,
      description: lesson.description,
      videoUrl: lesson.videoUrl,
      sourceName: lesson.sourceName,
      materialUrl: lesson.materialUrl,
      sourceCodeUrl: lesson.sourceCodeUrl,
      lessonOrder: lesson.lessonOrder,
      chapterTitle: lesson.chapterTitle,
      chapterOrder: lesson.chapterOrder,
      reviewQuestion: lesson.reviewQuestion,
      reviewOption1: lesson.reviewOption1,
      reviewOption2: lesson.reviewOption2,
      reviewOption3: lesson.reviewOption3,
      reviewOption4: lesson.reviewOption4,
      reviewAnswer: lesson.reviewAnswer,
      essayQuestion: lesson.essayQuestion,
    });
  };

  const handleDelete = async (lesson) => {
    const confirmed = window.confirm(`Xóa bài học "${lesson.title}"?`);
    if (!confirmed) return;

    const result = await adminService.deleteLesson(lesson.lessonId);
    if (result.success) {
      message.success("Đã xóa bài học");
      if (editingLesson?.lessonId === lesson.lessonId) {
        resetForm();
      }
      fetchLessons();
    } else {
      message.error(result.error || "Không thể xóa bài học");
    }
  };

  const handleSubmit = async (values) => {
    setSaving(true);

    const payload = {
      title: values.title,
      description: values.description,
      videoUrl: values.videoUrl,
      sourceName: values.sourceName,
      materialUrl: values.materialUrl,
      sourceCodeUrl: values.sourceCodeUrl,
      lessonOrder: values.lessonOrder,
      chapterTitle: values.chapterTitle,
      chapterOrder: values.chapterOrder,
      reviewQuestion: values.reviewQuestion,
      reviewOption1: values.reviewOption1,
      reviewOption2: values.reviewOption2,
      reviewOption3: values.reviewOption3,
      reviewOption4: values.reviewOption4,
      reviewAnswer: values.reviewAnswer,
      essayQuestion: values.essayQuestion,
    };

    const result = editingLesson
      ? await adminService.updateLesson(editingLesson.lessonId, payload)
      : await adminService.createLesson(courseId, payload);

    if (result.success) {
      message.success(editingLesson ? "Cập nhật bài học thành công" : "Thêm bài học thành công");
      resetForm();
      fetchLessons();
    } else {
      message.error(editingLesson ? "Không thể cập nhật bài học" : "Không thể thêm bài học");
    }

    setSaving(false);
  };

  const handlePdfUpload = async (event) => {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;

    if (file.type !== "application/pdf") {
      message.error("Vui lòng chọn tệp PDF.");
      return;
    }
    if (file.size > 15 * 1024 * 1024) {
      message.error("Tệp PDF không được vượt quá 15 MB.");
      return;
    }

    setPdfUploading(true);
    const result = await mediaService.uploadPdf(file);
    setPdfUploading(false);
    if (!result.success) {
      message.error(result.error);
      return;
    }

    form.setFieldValue("materialUrl", result.data.url);
    setPdfFileName(result.data.fileName);
    message.success("Đã tải tài liệu PDF lên.");
  };

  return (
    <Modal
      title={`Quản lý bài học - ${course?.course_name || ""}`}
      open={isOpen}
      onCancel={onClose}
      footer={null}
      width={1080}
      destroyOnClose
    >
      <div className="grid gap-5 lg:grid-cols-[0.95fr_1.05fr]">
        <section className="rounded-lg border border-[#d9e5df] bg-[#fbfefc] p-4">
          <div className="mb-4 flex items-center justify-between gap-3">
            <div>
              <p className="m-0 text-sm font-black uppercase tracking-wide text-[#087c5b]">
                Danh sách theo chương
              </p>
              <h3 className="m-0 mt-1 text-lg font-black text-[#10201c]">
                {lessons.length} bài học
              </h3>
            </div>
            <button
              type="button"
              onClick={fetchLessons}
              className="rounded-lg border border-[#d9e5df] bg-white px-3 py-2 text-sm font-bold text-[#61706b] transition hover:border-[#16a676] hover:text-[#087c5b]"
            >
              <FontAwesomeIcon icon={faRotateRight} className="mr-2" />
              Tải lại
            </button>
          </div>

          {loading ? (
            <div className="py-12 text-center text-sm font-semibold text-[#61706b]">
              Đang tải bài học...
            </div>
          ) : lessons.length === 0 ? (
            <div className="rounded-lg border border-dashed border-[#d9e5df] bg-white p-6 text-center text-sm font-semibold text-[#61706b]">
              Khóa học này chưa có bài học. Hãy thêm bài đầu tiên ở form bên phải.
            </div>
          ) : (
            <div className="max-h-[590px] space-y-3 overflow-y-auto pr-1">
              {lessons.map((lesson, index) => (
                <div
                  key={lesson.lessonId}
                  className={`rounded-lg border bg-white p-4 transition ${
                    editingLesson?.lessonId === lesson.lessonId
                      ? "border-[#16a676] shadow-sm"
                      : "border-[#d9e5df]"
                  }`}
                >
                  <div className="flex items-start gap-3">
                    <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-[#e9f8f1] text-xs font-black text-[#087c5b]">
                      {lesson.lessonOrder || index + 1}
                    </span>
                    <div className="min-w-0 flex-1">
                      <h4 className="m-0 text-sm font-black leading-6 text-[#10201c]">
                        {lesson.title}
                      </h4>
                      <p className="m-0 mt-1 line-clamp-2 text-xs leading-5 text-[#61706b]">
                        {lesson.description || "Chưa có mô tả"}
                      </p>
                      <div className="mt-2 flex flex-wrap gap-2 text-xs font-bold text-[#61706b]">
                        <span>{lesson.chapterTitle || "Chưa xếp chương"}</span>
                        <span>{lesson.sourceName || "YouTube"}</span>
                      </div>
                    </div>
                  </div>

                  <div className="mt-3 flex justify-end gap-2">
                    <button
                      type="button"
                      onClick={() => handleEdit(lesson)}
                      className="rounded-lg bg-[#e8f2fb] px-3 py-2 text-xs font-black text-[#2474b5] transition hover:bg-[#d7eafb]"
                    >
                      <FontAwesomeIcon icon={faEdit} className="mr-1" />
                      Sửa
                    </button>
                    <button
                      type="button"
                      onClick={() => handleDelete(lesson)}
                      className="rounded-lg bg-red-50 px-3 py-2 text-xs font-black text-red-600 transition hover:bg-red-100"
                    >
                      <FontAwesomeIcon icon={faTrash} className="mr-1" />
                      Xóa
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>

        <section className="rounded-lg border border-[#d9e5df] bg-white p-4">
          <div className="mb-4 flex items-center justify-between gap-3">
            <div>
              <p className="m-0 text-sm font-black uppercase tracking-wide text-[#087c5b]">
                Nội dung bài học
              </p>
              <h3 className="m-0 mt-1 text-lg font-black text-[#10201c]">
                {editingLesson ? "Cập nhật bài học" : "Thêm bài học mới"}
              </h3>
            </div>
            <button
              type="button"
              onClick={resetForm}
              className="rounded-lg border border-[#d9e5df] bg-[#fbfefc] px-3 py-2 text-sm font-bold text-[#10201c] transition hover:border-[#16a676] hover:text-[#087c5b]"
            >
              <FontAwesomeIcon icon={faPlus} className="mr-2" />
              Bài mới
            </button>
          </div>

          <Form
            form={form}
            layout="vertical"
            onFinish={handleSubmit}
            initialValues={{
              sourceName: "YouTube",
              chapterOrder: 1,
              chapterTitle: "Chương 1",
              lessonOrder: lessons.length + 1,
            }}
          >
            <Form.Item
              label="Tiêu đề bài học"
              name="title"
              rules={[
                { required: true, message: "Vui lòng nhập tiêu đề bài học" },
                { min: 3, message: "Tiêu đề cần ít nhất 3 ký tự" },
              ]}
            >
              <Input placeholder="Ví dụ: React Router V6" />
            </Form.Item>

            <Form.Item
              label="Mô tả ngắn"
              name="description"
              rules={[{ required: true, message: "Vui lòng nhập mô tả bài học" }]}
            >
              <TextArea rows={3} placeholder="Bài học này giúp người học nắm được..." />
            </Form.Item>

            <Form.Item
              label="Link video YouTube"
              name="videoUrl"
              rules={[
                { required: true, message: "Vui lòng nhập link video" },
                { type: "url", message: "Link video chưa hợp lệ" },
              ]}
            >
              <Input placeholder="https://www.youtube.com/watch?v=..." />
            </Form.Item>

            <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
              <Form.Item
                label="Tên chương"
                name="chapterTitle"
                rules={[{ required: true, message: "Vui lòng nhập tên chương" }]}
              >
                <Input placeholder="Ví dụ: Chương 1: Làm quen với React" />
              </Form.Item>

              <Form.Item
                label="Thứ tự chương"
                name="chapterOrder"
                rules={[
                  { required: true, message: "Vui lòng nhập thứ tự chương" },
                  { type: "number", min: 1, message: "Thứ tự từ 1 trở lên" },
                ]}
              >
                <InputNumber className="w-full" min={1} max={50} />
              </Form.Item>

              <Form.Item
                label="Nguồn"
                name="sourceName"
                rules={[{ required: true, message: "Vui lòng nhập nguồn video" }]}
              >
                <Input placeholder="F8 Official" />
              </Form.Item>

              <Form.Item
                label="Thứ tự"
                name="lessonOrder"
                rules={[
                  { required: true, message: "Vui lòng nhập thứ tự" },
                  { type: "number", min: 1, message: "Thứ tự từ 1 trở lên" },
                ]}
              >
                <InputNumber className="w-full" min={1} max={200} />
              </Form.Item>
            </div>

            <div className="mb-4 border-t border-[#d9e5df] pt-4">
              <h4 className="mb-3 text-base font-black text-[#10201c]">Câu hỏi cuối bài</h4>
              <Form.Item
                label="Câu trắc nghiệm"
                name="reviewQuestion"
                rules={[{ required: true, message: "Vui lòng nhập câu trắc nghiệm" }]}
              >
                <TextArea rows={2} placeholder="Nhập câu hỏi kiểm tra nội dung vừa học" />
              </Form.Item>

              <div className="grid grid-cols-1 gap-3 md:grid-cols-2">
                {[1, 2, 3, 4].map((number) => (
                  <Form.Item
                    key={number}
                    label={`Lựa chọn ${number}`}
                    name={`reviewOption${number}`}
                    rules={[{ required: true, message: `Vui lòng nhập lựa chọn ${number}` }]}
                  >
                    <Input placeholder={`Nội dung lựa chọn ${number}`} />
                  </Form.Item>
                ))}
              </div>

              <Form.Item
                label="Đáp án đúng"
                name="reviewAnswer"
                extra="Nhập đúng nội dung của một trong bốn lựa chọn trên."
                rules={[{ required: true, message: "Vui lòng nhập đáp án đúng" }]}
              >
                <Input placeholder="Nhập nguyên văn đáp án đúng" />
              </Form.Item>

              <Form.Item
                label="Câu tự luận"
                name="essayQuestion"
                rules={[{ required: true, message: "Vui lòng nhập câu tự luận" }]}
              >
                <TextArea rows={3} placeholder="Câu hỏi để học viên trình bày lại kiến thức của bài" />
              </Form.Item>
            </div>

            <div className="mb-6">
              <label className="mb-2 block text-sm font-medium text-[#10201c]">Tài liệu PDF</label>
              <div className="flex flex-wrap items-center gap-3">
                <label className="cursor-pointer rounded-lg border border-[#b9dfd1] bg-[#edf9f4] px-4 py-2 text-sm font-bold text-[#087c5b] transition hover:bg-[#ddf4ea]">
                  {pdfUploading ? "Đang tải PDF..." : "Chọn PDF từ thiết bị"}
                  <input
                    type="file"
                    accept="application/pdf"
                    className="hidden"
                    disabled={pdfUploading}
                    onChange={handlePdfUpload}
                  />
                </label>
                <span className="max-w-full truncate text-sm text-[#61706b]">
                  {pdfFileName || (materialValue ? "Đã có tài liệu" : "Chưa chọn tệp")}
                </span>
                {materialValue && (
                  <a
                    href={resolveMediaUrl(materialValue)}
                    target="_blank"
                    rel="noreferrer"
                    className="text-sm font-bold text-[#087c5b] hover:underline"
                  >
                    Xem PDF
                  </a>
                )}
              </div>
              <p className="mb-2 mt-2 text-xs text-[#61706b]">Tệp PDF tối đa 15 MB.</p>
              <Form.Item name="materialUrl" className="mb-0">
                <Input placeholder="Hoặc nhập liên kết tài liệu PDF có sẵn" />
              </Form.Item>
            </div>

            <Form.Item label="Link source code" name="sourceCodeUrl">
              <Input placeholder="https://github.com/example/source-code" />
            </Form.Item>

            <div className="flex justify-end gap-3 border-t border-[#d9e5df] pt-4">
              <button
                type="button"
                onClick={onClose}
                className="rounded-lg border border-[#d9e5df] px-5 py-2 text-sm font-bold text-[#61706b] transition hover:bg-[#f6faf8]"
              >
                Đóng
              </button>
              <button
                type="submit"
                disabled={saving || pdfUploading}
                className="rounded-lg bg-[#16a676] px-5 py-2 text-sm font-black text-white transition hover:bg-[#087c5b] disabled:opacity-60"
              >
                <FontAwesomeIcon icon={faVideo} className="mr-2" />
                {saving ? "Đang lưu..." : pdfUploading ? "Đang tải PDF..." : editingLesson ? "Cập nhật bài học" : "Thêm bài học"}
              </button>
            </div>
          </Form>
        </section>
      </div>
    </Modal>
  );
}

export default LessonManagerModal;
