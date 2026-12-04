package com.lms.dev.service;

import java.util.List;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import com.lms.dev.entity.Assessment;
import com.lms.dev.entity.Course;
import com.lms.dev.entity.User;
import com.lms.dev.repository.AssessmentRepository;
import com.lms.dev.repository.QuestionRepository;
import com.lms.dev.entity.Questions;
import com.lms.dev.dto.AssessmentSubmissionResponse;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.util.Map;
import java.util.UUID;


@Service
@RequiredArgsConstructor
@Slf4j
public class AssessmentService {

    private final AssessmentRepository assessmentRepository;
    private final QuestionRepository questionRepository;
    
    public List<Assessment> getAssessmentsByUserAndCourse(User user, Course course) {
        return assessmentRepository.findByUserAndCourse(user, course);
    }
    
    public ResponseEntity<List<Assessment>> getAssessmentByUser(User user){
    	return ResponseEntity.status(HttpStatus.CREATED).body(assessmentRepository.findByUser(user));
    }

    public Assessment createAssessment(Assessment assessment) {
        return assessmentRepository.save(assessment);
    }

    public void addMarks(Assessment assessment, int marks) {
        assessment.setMarks(marks);
    }

    public ResponseEntity<Assessment> saveAssessment(User user, Course course, Assessment assessment) {
        List<Assessment> existingAssessments = getAssessmentsByUserAndCourse(user, course);
        if (!existingAssessments.isEmpty()) {
            Assessment existingAssessment = existingAssessments.get(0);
            int newMarks = assessment.getMarks();

            if (newMarks > existingAssessment.getMarks()) {
                addMarks(existingAssessment, newMarks);
                Assessment updatedAssessment = createAssessment(existingAssessment);
                return ResponseEntity.status(HttpStatus.CREATED).body(updatedAssessment);
            } else {
                return ResponseEntity.status(HttpStatus.CREATED).body(null);
            }
        } else {
            assessment.setUser(user);
            assessment.setCourse(course);
            Assessment savedAssessment = createAssessment(assessment);
            return ResponseEntity.status(HttpStatus.CREATED).body(savedAssessment);
        }
    }

    @Transactional
    public AssessmentSubmissionResponse gradeAndSave(User user, Course course, Map<UUID, String> answers) {
        if (user == null || course == null) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy người dùng hoặc khóa học.");
        }

        List<Questions> questions = questionRepository.findByCourse(course);
        if (questions.isEmpty()) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Khóa học chưa có câu hỏi kiểm tra.");
        }

        int correct = (int) questions.stream()
                .filter(question -> question.getAnswer() != null
                        && question.getAnswer().equals(answers.get(question.getId())))
                .count();
        int score = Math.round(correct * 100f / questions.size());

        List<Assessment> existingAssessments = getAssessmentsByUserAndCourse(user, course);
        Assessment assessment = existingAssessments.isEmpty() ? new Assessment() : existingAssessments.get(0);
        int previousBest = existingAssessments.isEmpty() ? 0 : assessment.getMarks();

        if (existingAssessments.isEmpty() || score > previousBest) {
            assessment.setUser(user);
            assessment.setCourse(course);
            assessment.setMarks(score);
            assessmentRepository.save(assessment);
        }

        return new AssessmentSubmissionResponse(
                score,
                Math.max(previousBest, score),
                correct,
                questions.size(),
                score >= 60
        );
    }
}
