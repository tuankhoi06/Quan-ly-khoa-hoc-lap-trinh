package com.lms.dev.service;

import com.lms.dev.dto.QuestionRequest;
import com.lms.dev.entity.Course;
import com.lms.dev.entity.Questions;
import com.lms.dev.repository.CourseRepository;
import com.lms.dev.repository.QuestionRepository;
import org.springframework.stereotype.Service;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Service
public class QuestionService {

    private final QuestionRepository questionRepository;
    private final CourseRepository courseRepository;

    public QuestionService(QuestionRepository questionRepository, CourseRepository courseRepository) {
        this.questionRepository = questionRepository;
        this.courseRepository = courseRepository;
    }

    public Questions addQuestion(QuestionRequest request) {
        Course course = courseRepository.findById(request.getCourseId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy khóa học."));

        Questions question = new Questions();
        question.setQuestion(request.getQuestion());
        question.setOption1(request.getOption1());
        question.setOption2(request.getOption2());
        question.setOption3(request.getOption3());
        question.setOption4(request.getOption4());
        question.setAnswer(request.getAnswer());
        question.setCourse(course);

        return questionRepository.save(question);
    }

    public Questions updateQuestion(UUID id, QuestionRequest request) {
        Questions question = questionRepository.findById(id)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy câu hỏi."));

        Course course = courseRepository.findById(request.getCourseId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy khóa học."));

        question.setQuestion(request.getQuestion());
        question.setOption1(request.getOption1());
        question.setOption2(request.getOption2());
        question.setOption3(request.getOption3());
        question.setOption4(request.getOption4());
        question.setAnswer(request.getAnswer());
        question.setCourse(course);

        return questionRepository.save(question);
    }

    public void deleteQuestion(UUID id) {
        if (!questionRepository.existsById(id)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy câu hỏi.");
        }
        questionRepository.deleteById(id);
    }

    public List<Questions> getAllQuestionsByCourse(UUID courseId) {
        Course course = courseRepository.findById(courseId)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy khóa học."));
        return questionRepository.findByCourse(course);
    }

    public Optional<Questions> getQuestionById(UUID id) {
        return questionRepository.findById(id);
    }
}
