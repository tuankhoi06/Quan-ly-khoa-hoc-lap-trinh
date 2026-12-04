package com.lms.dev.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.UUID;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class FeedbackRequest {
    @NotNull(message = "course_id không được để trống.")
    private UUID course_id;
    @NotBlank(message = "Nội dung phản hồi không được để trống.")
    @Size(max = 2000, message = "Phản hồi không được vượt quá 2000 ký tự.")
    private String comment;
}
