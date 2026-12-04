package com.lms.dev.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.UUID;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class QuestionRequest {
    @NotBlank(message = "Câu hỏi không được để trống.")
    private String question;
    @NotBlank(message = "Lựa chọn 1 không được để trống.")
    private String option1;
    @NotBlank(message = "Lựa chọn 2 không được để trống.")
    private String option2;
    @NotBlank(message = "Lựa chọn 3 không được để trống.")
    private String option3;
    @NotBlank(message = "Lựa chọn 4 không được để trống.")
    private String option4;
    @NotBlank(message = "Đáp án không được để trống.")
    private String answer;
    @NotNull(message = "courseId không được để trống.")
    private UUID courseId;
}
