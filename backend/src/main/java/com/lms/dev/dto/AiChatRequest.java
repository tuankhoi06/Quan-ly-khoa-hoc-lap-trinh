package com.lms.dev.dto;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import java.util.List;

public record AiChatRequest(
        @NotBlank(message = "Nội dung câu hỏi không được để trống.")
        @Size(max = 4000, message = "Câu hỏi không được vượt quá 4000 ký tự.")
        String message,
        @Valid List<AiChatMessage> history
) {
}
