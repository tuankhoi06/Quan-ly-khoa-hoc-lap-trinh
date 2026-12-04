package com.lms.dev.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record UserUpdateRequest(
        @NotBlank(message = "Họ tên không được để trống.")
        @Size(max = 120, message = "Họ tên không được vượt quá 120 ký tự.")
        String username,
        @NotBlank(message = "Email không được để trống.")
        @Email(message = "Email không đúng định dạng.")
        String email,
        @Size(max = 30, message = "Số điện thoại không được vượt quá 30 ký tự.")
        String mobileNumber,
        String dob,
        String gender,
        String location,
        String profession,
        @JsonProperty("linkedin_url") String linkedinUrl,
        @JsonProperty("github_url") String githubUrl
) {
}
