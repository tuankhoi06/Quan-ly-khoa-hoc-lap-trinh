package com.lms.dev.dto;


import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.UUID;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.PositiveOrZero;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class ProgressRequest {

    @NotNull(message = "userId không được để trống.")
    private UUID userId;
    @NotNull(message = "courseId không được để trống.")
    private UUID courseId;
    @PositiveOrZero(message = "playedTime không được âm.")
    private float playedTime;
    @PositiveOrZero(message = "duration không được âm.")
    private float duration;
}
