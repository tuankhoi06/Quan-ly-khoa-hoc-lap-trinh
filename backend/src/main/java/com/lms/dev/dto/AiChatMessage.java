package com.lms.dev.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public record AiChatMessage(
        @Pattern(regexp = "user|assistant", message = "Role lịch sử chat không hợp lệ.") String role,
        @NotBlank(message = "Nội dung lịch sử chat không được để trống.")
        @Size(max = 4000, message = "Tin nhắn lịch sử không được vượt quá 4000 ký tự.")
        String content
) {
}
