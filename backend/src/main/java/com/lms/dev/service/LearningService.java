package com.lms.dev.service;

import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.lms.dev.dto.EnrollRequest;
import com.lms.dev.entity.Course;
import com.lms.dev.entity.Learning;
import com.lms.dev.entity.Progress;
import com.lms.dev.entity.User;
import com.lms.dev.repository.CourseRepository;
import com.lms.dev.repository.LearningRepository;
import com.lms.dev.repository.ProgressRepository;
import com.lms.dev.repository.UserRepository;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.web.server.ResponseStatusException;

@RequiredArgsConstructor
@Service
public class LearningService {

    private final LearningRepository learningRepository;

    private final UserRepository userRepository;

    private final CourseRepository courseRepository;
    
    private final ProgressRepository progressRepository;

    public List<Course> getLearningCourses(UUID userId) {
        return learningRepository.findCoursesByUserId(userId);
    }
    
    public List<Learning> getEnrollments() {
    	return learningRepository.findAll();
    }

    public String enrollCourse(EnrollRequest enrollRequest) {
        User user = userRepository.findById(enrollRequest.getUserId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy người dùng."));
        Course course = courseRepository.findById(enrollRequest.getCourseId())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy khóa học."));
        return enrollCourse(user, course);
    }

    public String enrollCourse(User user, Course course) {
        Learning existingLearning = learningRepository.findFirstByUserAndCourseOrderByIdAsc(user, course);
        if (existingLearning != null) {
            return "Course already enrolled";
        }

        Progress progress = new Progress();
        progress.setUser(user);
        progress.setCourse(course);
        progressRepository.save(progress);

        Learning learning = new Learning();
        learning.setUser(user);
        learning.setCourse(course);
        learningRepository.save(learning);

        return "Enrolled successfully";
    }


    public void unenrollCourse(UUID id, UUID actorUserId, boolean admin) {
        Learning enrollment = learningRepository.findById(id)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy đăng ký học."));
        if (!admin && (enrollment.getUser() == null || !actorUserId.equals(enrollment.getUser().getId()))) {
            throw new AccessDeniedException("You cannot remove another user's enrollment.");
        }
        learningRepository.delete(enrollment);
    }
}

