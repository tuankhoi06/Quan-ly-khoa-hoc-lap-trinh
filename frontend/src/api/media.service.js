import api from "./api";
import { API_BASE_URL } from "./constant";

async function upload(path, file) {
  const formData = new FormData();
  formData.append("file", file);

  try {
    const { data } = await api.post(path, formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    return { success: true, data };
  } catch (error) {
    return {
      success: false,
      error: error.response?.data?.message || "Không thể tải tệp lên máy chủ.",
    };
  }
}

export const mediaService = {
  uploadImage(file) {
    return upload("/api/files/images", file);
  },

  uploadPdf(file) {
    return upload("/api/files/documents", file);
  },
};

export function resolveMediaUrl(value) {
  if (!value) return "";
  if (/^(https?:|data:|blob:)/i.test(value)) return value;
  return `${API_BASE_URL}${value.startsWith("/") ? value : `/${value}`}`;
}
