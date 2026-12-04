package com.lms.dev.service;

import com.lms.dev.entity.Course;
import com.lms.dev.entity.CourseLesson;
import com.lms.dev.repository.CourseLessonRepository;
import com.lms.dev.repository.CourseRepository;
import com.lms.dev.repository.LessonProgressRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.cache.annotation.CacheEvict;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.UUID;

@Service
@RequiredArgsConstructor
public class CourseLessonService {

    private final CourseLessonRepository courseLessonRepository;
    private final CourseRepository courseRepository;
    private final LessonProgressRepository lessonProgressRepository;

    @Cacheable(cacheNames = "courseLessons", key = "#courseId")
    public List<CourseLesson> getLessonsByCourse(UUID courseId) {
        return courseLessonRepository.findByCourseId(courseId);
    }

    @CacheEvict(cacheNames = "courseLessons", allEntries = true)
    public CourseLesson createLesson(UUID courseId, CourseLesson lesson) {
        Course course = courseRepository.findById(courseId).orElseThrow();
        lesson.setCourse(course);
        return courseLessonRepository.save(lesson);
    }

    @CacheEvict(cacheNames = "courseLessons", allEntries = true)
    public CourseLesson updateLesson(UUID lessonId, CourseLesson updatedLesson) {
        CourseLesson lesson = courseLessonRepository.findById(lessonId).orElseThrow();
        lesson.setTitle(updatedLesson.getTitle());
        lesson.setDescription(updatedLesson.getDescription());
        lesson.setVideoUrl(updatedLesson.getVideoUrl());
        lesson.setSourceName(updatedLesson.getSourceName());
        lesson.setMaterialUrl(updatedLesson.getMaterialUrl());
        lesson.setSourceCodeUrl(updatedLesson.getSourceCodeUrl());
        lesson.setDurationMinutes(updatedLesson.getDurationMinutes());
        lesson.setLessonOrder(updatedLesson.getLessonOrder());
        lesson.setChapterTitle(updatedLesson.getChapterTitle());
        lesson.setChapterOrder(updatedLesson.getChapterOrder());
        lesson.setReviewQuestion(updatedLesson.getReviewQuestion());
        lesson.setReviewOption1(updatedLesson.getReviewOption1());
        lesson.setReviewOption2(updatedLesson.getReviewOption2());
        lesson.setReviewOption3(updatedLesson.getReviewOption3());
        lesson.setReviewOption4(updatedLesson.getReviewOption4());
        lesson.setReviewAnswer(updatedLesson.getReviewAnswer());
        lesson.setEssayQuestion(updatedLesson.getEssayQuestion());
        return courseLessonRepository.save(lesson);
    }

    @CacheEvict(cacheNames = "courseLessons", allEntries = true)
    @Transactional
    public void deleteLesson(UUID lessonId) {
        if (!courseLessonRepository.existsById(lessonId)) {
            throw new IllegalArgumentException("Không tìm thấy bài học cần xóa.");
        }
        lessonProgressRepository.deleteByLessonId(lessonId);
        courseLessonRepository.deleteById(lessonId);
    }
}
