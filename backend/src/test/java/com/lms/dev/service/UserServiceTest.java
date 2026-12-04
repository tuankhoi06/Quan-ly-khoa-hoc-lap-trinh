package com.lms.dev.service;

import com.lms.dev.entity.User;
import com.lms.dev.enums.UserRole;
import com.lms.dev.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.springframework.security.crypto.password.PasswordEncoder;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class UserServiceTest {

    @Test
    void publicRegistrationAlwaysCreatesInactiveUserRole() {
        UserRepository repository = mock(UserRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);
        when(encoder.encode("strong-password")).thenReturn("encoded-password");
        when(repository.save(any(User.class))).thenAnswer(invocation -> invocation.getArgument(0));

        UserService service = new UserService(repository, encoder);
        User request = new User();
        request.setEmail("attacker@example.com");
        request.setUsername("Attacker");
        request.setPassword("strong-password");
        request.setRole(UserRole.ADMIN);

        User saved = service.createUnverifiedUser(request);

        assertEquals(UserRole.USER, saved.getRole());
        assertFalse(saved.getIsActive());
        assertEquals("encoded-password", saved.getPassword());
    }
}
