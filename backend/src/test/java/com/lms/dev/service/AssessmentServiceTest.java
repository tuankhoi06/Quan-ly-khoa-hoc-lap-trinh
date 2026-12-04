package com.lms.dev.service;

import com.lms.dev.dto.AssessmentSubmissionResponse;
import com.lms.dev.entity.Assessment;
import com.lms.dev.entity.Course;
import com.lms.dev.entity.Questions;
import com.lms.dev.entity.User;
import com.lms.dev.repository.AssessmentRepository;
import com.lms.dev.repository.QuestionRepository;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Map;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class AssessmentServiceTest {

    @Test
    void scoreIsCalculatedFromServerSideAnswers() {
        AssessmentRepository assessmentRepository = mock(AssessmentRepository.class);
        QuestionRepository questionRepository = mock(QuestionRepository.class);
        AssessmentService service = new AssessmentService(assessmentRepository, questionRepository);

        User user = new User();
        Course course = new Course();
        Questions first = question("A");
        Questions second = question("B");

        when(questionRepository.findByCourse(course)).thenReturn(List.of(first, second));
        when(assessmentRepository.findByUserAndCourse(user, course)).thenReturn(List.of());
        when(assessmentRepository.save(any(Assessment.class))).thenAnswer(invocation -> invocation.getArgument(0));

        AssessmentSubmissionResponse result = service.gradeAndSave(
                user,
                course,
                Map.of(first.getId(), "A", second.getId(), "B")
        );

        assertEquals(100, result.score());
        assertEquals(2, result.correctAnswers());
        assertTrue(result.passed());
        verify(assessmentRepository).save(any(Assessment.class));
    }

    private Questions question(String answer) {
        Questions question = new Questions();
        question.setId(UUID.randomUUID());
        question.setAnswer(answer);
        return question;
    }
}
