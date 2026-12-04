package com.lms.dev.controller;

import java.util.List;
import java.util.UUID;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import com.lms.dev.dto.DiscussionRequest;
import com.lms.dev.entity.Discussion;
import com.lms.dev.service.DiscussionService;
import com.lms.dev.security.CurrentUserService;
import lombok.RequiredArgsConstructor;
import jakarta.validation.Valid;

@RestController
@RequestMapping("/api/discussions")
@RequiredArgsConstructor
public class DiscussionController {

    private final DiscussionService discussionService;
    private final CurrentUserService currentUserService;

    @GetMapping("/{courseId}")
    public ResponseEntity<List<Discussion>> getDiscussionsAndCourse(@PathVariable UUID courseId) {
        List<Discussion> discussions = discussionService.getDiscussionsCourse(courseId);
        return ResponseEntity.ok(discussions);
    }

    @PostMapping("/addMessage")
    public ResponseEntity<Discussion> createDiscussion(@Valid @RequestBody DiscussionRequest discussionRequest) {
        Discussion discussion = discussionService.createDiscussion(discussionRequest, currentUserService.getName());
        return ResponseEntity.status(HttpStatus.CREATED).body(discussion);
    }
}
