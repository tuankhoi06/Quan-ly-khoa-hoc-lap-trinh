package com.lms.dev.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.UUID;
import jakarta.validation.constraints.NotNull;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class EnrollRequest {
	@NotNull(message = "userId không được để trống.")
	private UUID userId;
    @NotNull(message = "courseId không được để trống.")
    private UUID courseId;
}
