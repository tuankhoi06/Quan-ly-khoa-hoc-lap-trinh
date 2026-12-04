package com.lms.dev.service;

import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

import com.lms.dev.dto.UserProfileResponse;
import com.lms.dev.dto.UserUpdateRequest;
import com.lms.dev.entity.User;
import com.lms.dev.enums.UserRole;
import com.lms.dev.repository.UserRepository;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.List;
import java.util.UUID;

@RequiredArgsConstructor
@Service
public class UserService {

    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    public List<User> getAllUsers() {
        return userRepository.findAll();
    }

    public List<UserProfileResponse> getAllUserProfiles() {
        return userRepository.findAllProfiles();
    }

    public User getUserById(UUID id) {
        return userRepository.findById(id).orElse(null);
    }

    public UserProfileResponse getUserProfileById(UUID id) {
        return userRepository.findProfileById(id).orElse(null);
    }

    public User createUser(User user) {
        if (user.getPassword() == null || user.getPassword().isBlank()) {
            throw new IllegalArgumentException("Mật khẩu không được để trống.");
        }
        user.setPassword(passwordEncoder.encode(user.getPassword()));
        if (user.getIsActive() == null) {
            user.setIsActive(true);
        }
        return userRepository.save(user);
    }

    public User createUnverifiedUser(User user) {
        if (user.getPassword() == null || user.getPassword().isBlank()) {
            throw new IllegalArgumentException("Mật khẩu không được để trống.");
        }
        user.setPassword(passwordEncoder.encode(user.getPassword()));
        user.setRole(UserRole.USER);
        user.setIsActive(false);
        return userRepository.save(user);
    }

    public User saveUser(User user) {
        return userRepository.save(user);
    }

    public void updateUserProfile(MultipartFile file, UUID id) throws IOException {
        User user = getUserById(id);
        if (user == null) return;
        user.setProfileImage(file.getBytes());
        userRepository.save(user);
    }

    public User updateUser(UUID id, UserUpdateRequest updatedUser) {
        User existingUser = userRepository.findById(id).orElse(null);
        if (existingUser != null) {
            existingUser.setUsername(updatedUser.username());
            existingUser.setEmail(updatedUser.email());
            existingUser.setDob(updatedUser.dob());
            existingUser.setMobileNumber(updatedUser.mobileNumber());
            existingUser.setGender(updatedUser.gender());
            existingUser.setLocation(updatedUser.location());
            existingUser.setProfession(updatedUser.profession());
            existingUser.setLinkedin_url(updatedUser.linkedinUrl());
            existingUser.setGithub_url(updatedUser.githubUrl());
            return userRepository.save(existingUser);
        }
        return null;
    }
    
    public User getUserByEmail(String email) {
        return userRepository.findByEmail(email);
    }
    
    public User authenticateUser(String email, String password) {
        return userRepository.findByEmailAndPassword(email, password);
    }

    public void deleteUser(UUID id) {
        userRepository.deleteById(id);
    }
}
