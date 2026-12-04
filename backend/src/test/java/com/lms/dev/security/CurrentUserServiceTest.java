package com.lms.dev.security;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.context.SecurityContextHolder;

import java.util.List;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;

class CurrentUserServiceTest {

    private final CurrentUserService currentUserService = new CurrentUserService();

    @AfterEach
    void clearContext() {
        SecurityContextHolder.clearContext();
    }

    @Test
    void regularUserCanOnlyAccessOwnData() {
        UUID userId = UUID.randomUUID();
        authenticate(userId, "ROLE_USER");

        assertDoesNotThrow(() -> currentUserService.requireSelfOrAdmin(userId));
        assertThrows(
                AccessDeniedException.class,
                () -> currentUserService.requireSelfOrAdmin(UUID.randomUUID())
        );
    }

    @Test
    void adminCanAccessAnotherUsersData() {
        authenticate(UUID.randomUUID(), "ROLE_ADMIN");
        assertDoesNotThrow(() -> currentUserService.requireSelfOrAdmin(UUID.randomUUID()));
    }

    private void authenticate(UUID userId, String role) {
        UserPrincipal principal = new UserPrincipal(
                userId,
                "Test User",
                "test@example.com",
                "encoded",
                List.of(new SimpleGrantedAuthority(role)),
                true
        );
        SecurityContextHolder.getContext().setAuthentication(
                new UsernamePasswordAuthenticationToken(principal, null, principal.getAuthorities())
        );
    }
}
