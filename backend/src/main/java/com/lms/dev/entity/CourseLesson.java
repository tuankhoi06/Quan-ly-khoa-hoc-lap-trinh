package com.lms.dev.entity;

import com.fasterxml.jackson.annotation.JsonIgnore;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.PositiveOrZero;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.EqualsAndHashCode;
import lombok.NoArgsConstructor;
import lombok.ToString;
import org.hibernate.annotations.GenericGenerator;

import java.util.UUID;

@Entity
@Table(name = "course_lessons")
@Data
@AllArgsConstructor
@NoArgsConstructor
public class CourseLesson {

    @Id
    @GeneratedValue(generator = "uuid2")
    @GenericGenerator(name = "uuid2", strategy = "org.hibernate.id.UUIDGenerator")
    @Column(name = "lesson_id", updatable = false, nullable = false, columnDefinition = "uuid")
    private UUID lessonId;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "course_id", nullable = false)
    @JsonIgnore
    @ToString.Exclude
    @EqualsAndHashCode.Exclude
    private Course course;

    @Column(nullable = false)
    @NotBlank(message = "Tên bài học không được để trống.")
    private String title;

    @Column(columnDefinition = "text")
    private String description;

    @Column(nullable = false)
    @NotBlank(message = "Video URL không được để trống.")
    private String videoUrl;

    private String sourceName;

    private String materialUrl;

    private String sourceCodeUrl;

    @Column(name = "duration_minutes")
    @PositiveOrZero(message = "Thời lượng bài học không được âm.")
    private Integer durationMinutes;

    @Column(name = "lesson_order")
    private Integer lessonOrder;

    @Column(name = "chapter_title")
    private String chapterTitle;

    @Column(name = "chapter_order")
    private Integer chapterOrder;

    @Column(name = "review_question", columnDefinition = "text")
    private String reviewQuestion;

    private String reviewOption1;

    private String reviewOption2;

    private String reviewOption3;

    private String reviewOption4;

    private String reviewAnswer;

    @Column(name = "essay_question", columnDefinition = "text")
    private String essayQuestion;
}
