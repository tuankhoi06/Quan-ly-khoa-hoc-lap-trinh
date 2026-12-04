package com.lms.dev.dto;

import jakarta.validation.constraints.NotEmpty;

import java.util.Map;
import java.util.UUID;

public record AssessmentSubmissionRequest(
        @NotEmpty(message = "Vui lòng trả lời ít nhất một câu hỏi.")
        Map<UUID, String> answers
) {
}
