package com.lms.dev.validation;

import com.lms.dev.dto.EnrollRequest;
import com.lms.dev.entity.User;
import jakarta.validation.Validation;
import jakarta.validation.Validator;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertFalse;

class RequestValidationTest {

    private final Validator validator = Validation.buildDefaultValidatorFactory().getValidator();

    @Test
    void invalidRegistrationIsRejected() {
        User user = new User();
        user.setUsername("");
        user.setEmail("not-an-email");
        user.setPassword("short");

        assertFalse(validator.validate(user).isEmpty());
    }

    @Test
    void enrollmentRequiresUserAndCourseIds() {
        assertFalse(validator.validate(new EnrollRequest()).isEmpty());
    }
}
