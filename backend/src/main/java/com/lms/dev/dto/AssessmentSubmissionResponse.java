package com.lms.dev.dto;

public record AssessmentSubmissionResponse(
        int score,
        int bestScore,
        int correctAnswers,
        int totalQuestions,
        boolean passed
) {
}
