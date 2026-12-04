package com.lms.dev.controller;

import com.lms.dev.dto.QuestionRequest;
import com.lms.dev.dto.QuestionResponse;
import com.lms.dev.entity.Questions;
import com.lms.dev.security.CurrentUserService;
import com.lms.dev.service.QuestionService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.UUID;
import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/questions")
public class QuestionController {

    private final QuestionService questionService;
    private final CurrentUserService currentUserService;

    public QuestionController(QuestionService questionService, CurrentUserService currentUserService) {
        this.questionService = questionService;
        this.currentUserService = currentUserService;
    }

    @PreAuthorize("hasRole('ADMIN')")
    @PostMapping
    public ResponseEntity<Questions> addQuestion(@Valid @RequestBody QuestionRequest request) {
        Questions question = questionService.addQuestion(request);
        return new ResponseEntity<>(question, HttpStatus.CREATED);
    }

    @PreAuthorize("hasRole('ADMIN')")
    @PutMapping("/{id}")
    public ResponseEntity<Questions> updateQuestion(@PathVariable UUID id, @Valid @RequestBody QuestionRequest request) {
        Questions updated = questionService.updateQuestion(id, request);
        return new ResponseEntity<>(updated, HttpStatus.OK);
    }

    @PreAuthorize("hasRole('ADMIN')")
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteQuestion(@PathVariable UUID id) {
        questionService.deleteQuestion(id);
        return new ResponseEntity<>(HttpStatus.NO_CONTENT);
    }

    @GetMapping("/course/{courseId}")
    public ResponseEntity<List<QuestionResponse>> getAllByCourse(@PathVariable UUID courseId) {
        List<Questions> questions = questionService.getAllQuestionsByCourse(courseId);
        boolean includeAnswer = currentUserService.isAdmin();
        return ResponseEntity.ok(questions.stream().map(question -> toResponse(question, includeAnswer)).toList());
    }

    @GetMapping("/{id}")
    public ResponseEntity<QuestionResponse> getById(@PathVariable UUID id) {
        boolean includeAnswer = currentUserService.isAdmin();
        return questionService.getQuestionById(id)
                .map(question -> ResponseEntity.ok(toResponse(question, includeAnswer)))
                .orElse(new ResponseEntity<>(HttpStatus.NOT_FOUND));
    }

    private QuestionResponse toResponse(Questions question, boolean includeAnswer) {
        return new QuestionResponse(
                question.getId(),
                question.getQuestion(),
                question.getOption1(),
                question.getOption2(),
                question.getOption3(),
                question.getOption4(),
                includeAnswer ? question.getAnswer() : null
        );
    }
}
