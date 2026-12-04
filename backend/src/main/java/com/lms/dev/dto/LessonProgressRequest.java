package com.lms.dev.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.UUID;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.PositiveOrZero;
import jakarta.validation.constraints.Size;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class LessonProgressRequest {
    @NotNull(message = "userId không được để trống.")
    private UUID userId;
    @NotNull(message = "lessonId không được để trống.")
    private UUID lessonId;
    @PositiveOrZero(message = "playedTime không được âm.")
    private float playedTime;
    @PositiveOrZero(message = "duration không được âm.")
    private float duration;
    private String selectedReviewAnswer;
    @Size(max = 5000, message = "Câu trả lời tự luận không được vượt quá 5000 ký tự.")
    private String essayAnswer;
}
