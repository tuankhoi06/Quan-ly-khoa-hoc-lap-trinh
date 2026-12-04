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
public class DiscussionRequest {

    @NotNull(message = "course_id không được để trống.")
    private UUID course_id;
    @NotBlank(message = "Nội dung thảo luận không được để trống.")
    @Size(max = 4000, message = "Nội dung thảo luận không được vượt quá 4000 ký tự.")
    private String content;
    private String name;
}

