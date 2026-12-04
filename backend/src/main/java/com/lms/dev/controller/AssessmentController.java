package com.lms.dev.controller;

import java.util.List;
import java.util.UUID;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.lms.dev.entity.Assessment;
import com.lms.dev.entity.Course;
import com.lms.dev.entity.User;
import com.lms.dev.service.AssessmentService;
import com.lms.dev.service.CourseService;
import com.lms.dev.service.UserService;
import com.lms.dev.dto.AssessmentSubmissionRequest;
import com.lms.dev.dto.AssessmentSubmissionResponse;
import com.lms.dev.security.CurrentUserService;
import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/assessments")
public class AssessmentController {

    @Autowired
    private AssessmentService assessmentService;
    
    @Autowired
    private UserService userService;
    
    @Autowired
    private CourseService courseService;

    @Autowired
    private CurrentUserService currentUserService;

    @GetMapping("/user/{userId}/course/{courseId}")
    public ResponseEntity<List<Assessment>> getAssessmentsByUserAndCourse(
            @PathVariable UUID userId,
            @PathVariable UUID courseId
    ) {
        currentUserService.requireSelfOrAdmin(userId);
        User user = userService.getUserById(userId);
        Course course = courseService.getCourseById(courseId);

        List<Assessment> assessments = assessmentService.getAssessmentsByUserAndCourse(user, course);
        return ResponseEntity.ok(assessments);
    }
    
    @GetMapping("/performance/{userId}")
    public ResponseEntity<List<Assessment>> getAssessmentsByUser(@PathVariable UUID userId){
	    currentUserService.requireSelfOrAdmin(userId);
        User user = userService.getUserById(userId);
    	return assessmentService.getAssessmentByUser(user);
    }
    
    @PostMapping("/add/{userId}/{courseId}")
    public ResponseEntity<AssessmentSubmissionResponse> addAssessmentWithMarks(
            @PathVariable UUID userId,
            @PathVariable UUID courseId,
            @Valid @RequestBody AssessmentSubmissionRequest request) {
    	
        currentUserService.requireSelfOrAdmin(userId);
        User user = userService.getUserById(userId);
        Course course = courseService.getCourseById(courseId);
        return ResponseEntity.status(201).body(assessmentService.gradeAndSave(user, course, request.answers()));
    }
}
