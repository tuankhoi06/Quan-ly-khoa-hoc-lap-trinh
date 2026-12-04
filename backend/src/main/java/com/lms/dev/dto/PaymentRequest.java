package com.lms.dev.dto;

import jakarta.validation.constraints.NotNull;
import java.util.UUID;

public record PaymentRequest(
        @NotNull(message = "userId không được để trống.") UUID userId,
        @NotNull(message = "courseId không được để trống.") UUID courseId
) {
}
