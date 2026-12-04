package com.lms.dev.controller;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import com.lms.dev.dto.ProgressRequest;
import com.lms.dev.service.ProgressService;
import com.lms.dev.security.CurrentUserService;

import java.util.UUID;
import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/progress")
public class ProgressController {

    @Autowired
    private ProgressService progressService;

    @Autowired
    private CurrentUserService currentUserService;

    @GetMapping("/{userId}/{courseId}")
    public float getProgress(@PathVariable UUID userId, @PathVariable UUID courseId) {
        currentUserService.requireSelfOrAdmin(userId);
        return progressService.getProgress(userId, courseId);
    }

    @PutMapping("/update-progress")
    public ResponseEntity<String> updateProgress(@Valid @RequestBody ProgressRequest request) {
        currentUserService.requireSelfOrAdmin(request.getUserId());
        return progressService.updateProgress(request);
    }
    
    @PutMapping("/update-duration")
    public ResponseEntity<String> updateDuration(@Valid @RequestBody ProgressRequest request) {
        currentUserService.requireSelfOrAdmin(request.getUserId());
        return progressService.updateDuration(request);
    }
}
