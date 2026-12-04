package com.lms.dev.security;

import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.authentication.AuthenticationCredentialsNotFoundException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Component;

import java.util.UUID;

@Component
public class CurrentUserService {

    public UserPrincipal requirePrincipal() {
        Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
        if (authentication == null
                || !authentication.isAuthenticated()
                || !(authentication.getPrincipal() instanceof UserPrincipal principal)) {
            throw new AuthenticationCredentialsNotFoundException("Authentication is required.");
        }
        return principal;
    }

    public UUID getUserId() {
        return requirePrincipal().getId();
    }

    public String getEmail() {
        return requirePrincipal().getEmail();
    }

    public String getName() {
        return requirePrincipal().getName();
    }

    public boolean isAdmin() {
        return requirePrincipal().getAuthorities().stream()
                .anyMatch(authority -> "ROLE_ADMIN".equals(authority.getAuthority()));
    }

    public void requireSelfOrAdmin(UUID requestedUserId) {
        if (requestedUserId == null || (!isAdmin() && !getUserId().equals(requestedUserId))) {
            throw new AccessDeniedException("You cannot access another user's data.");
        }
    }

    public void requireEmailOwnerOrAdmin(String requestedEmail) {
        if (requestedEmail == null || (!isAdmin() && !getEmail().equalsIgnoreCase(requestedEmail.trim()))) {
            throw new AccessDeniedException("You cannot access another user's data.");
        }
    }
}
