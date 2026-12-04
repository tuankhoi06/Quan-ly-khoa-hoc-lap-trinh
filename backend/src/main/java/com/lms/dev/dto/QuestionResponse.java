package com.lms.dev.dto;

import com.fasterxml.jackson.annotation.JsonInclude;

import java.util.UUID;

@JsonInclude(JsonInclude.Include.NON_NULL)
public record QuestionResponse(
        UUID id,
        String question,
        String option1,
        String option2,
        String option3,
        String option4,
        String answer
) {
}
