package com.lms.dev.exception;

import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.HttpRequestMethodNotSupportedException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.core.AuthenticationException;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.web.server.ResponseStatusException;
import org.springframework.web.servlet.NoHandlerFoundException;
import lombok.extern.slf4j.Slf4j;

import java.time.Instant;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.UUID;
import java.util.stream.Collectors;

@RestControllerAdvice
@Slf4j
public class GlobalExceptionHandler {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<Map<String, Object>> handleValidation(
            HttpServletRequest request,
            MethodArgumentNotValidException ex) {
        Map<String, String> fieldErrors = ex.getBindingResult().getFieldErrors().stream()
                .collect(Collectors.toMap(
                        error -> error.getField(),
                        error -> error.getDefaultMessage() == null ? "Dữ liệu không hợp lệ." : error.getDefaultMessage(),
                        (first, ignored) -> first,
                        LinkedHashMap::new
                ));
        Map<String, Object> body = errorBody(
                request,
                HttpStatus.BAD_REQUEST,
                "Validation Failed",
                "Dữ liệu gửi lên không hợp lệ."
        );
        body.put("fieldErrors", fieldErrors);
        return ResponseEntity.badRequest().body(body);
    }

    @ExceptionHandler(HttpMessageNotReadableException.class)
    public ResponseEntity<Map<String, Object>> handleUnreadableBody(
            HttpServletRequest request,
            HttpMessageNotReadableException ex) {
        return ResponseEntity.badRequest().body(errorBody(
                request,
                HttpStatus.BAD_REQUEST,
                "Bad Request",
                "Nội dung JSON không hợp lệ."
        ));
    }

    @ExceptionHandler(AuthenticationException.class)
    public ResponseEntity<Map<String, Object>> handleAuthentication(
            HttpServletRequest request,
            AuthenticationException ex) {
        return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(errorBody(
                request,
                HttpStatus.UNAUTHORIZED,
                "Unauthorized",
                "Thông tin xác thực không hợp lệ."
        ));
    }

    @ExceptionHandler(AccessDeniedException.class)
    public ResponseEntity<Map<String, Object>> handleAccessDenied(
            HttpServletRequest request,
            AccessDeniedException ex) {
        return ResponseEntity.status(HttpStatus.FORBIDDEN).body(errorBody(
                request,
                HttpStatus.FORBIDDEN,
                "Forbidden",
                "Bạn không có quyền thực hiện thao tác này."
        ));
    }

    @ExceptionHandler(DataIntegrityViolationException.class)
    public ResponseEntity<Map<String, Object>> handleDataConflict(
            HttpServletRequest request,
            DataIntegrityViolationException ex) {
        return ResponseEntity.status(HttpStatus.CONFLICT).body(errorBody(
                request,
                HttpStatus.CONFLICT,
                "Conflict",
                "Dữ liệu trùng lặp hoặc vi phạm ràng buộc."
        ));
    }

    @ExceptionHandler(HttpRequestMethodNotSupportedException.class)
    public ResponseEntity<Map<String, Object>> handleMethodNotSupported(
            HttpServletRequest request,
            HttpRequestMethodNotSupportedException ex) {

        return ResponseEntity.status(HttpStatus.METHOD_NOT_ALLOWED).body(errorBody(
                request,
                HttpStatus.METHOD_NOT_ALLOWED,
                "Method Not Allowed",
                "HTTP method không được hỗ trợ cho endpoint này."
        ));
    }

    @ExceptionHandler(NoHandlerFoundException.class)
    public ResponseEntity<Map<String, Object>> handleNotFound(
            HttpServletRequest request,
            NoHandlerFoundException ex) {

        return ResponseEntity.status(HttpStatus.NOT_FOUND).body(errorBody(
                request,
                HttpStatus.NOT_FOUND,
                "Not Found",
                "Không tìm thấy endpoint được yêu cầu."
        ));
    }

    @ExceptionHandler(ResponseStatusException.class)
    public ResponseEntity<Map<String, Object>> handleResponseStatusException(
            HttpServletRequest request,
            ResponseStatusException ex) {

        HttpStatus status = HttpStatus.resolve(ex.getStatusCode().value());
        HttpStatus resolvedStatus = status == null ? HttpStatus.INTERNAL_SERVER_ERROR : status;
        return ResponseEntity.status(ex.getStatusCode()).body(errorBody(
                request,
                resolvedStatus,
                resolvedStatus.getReasonPhrase(),
                ex.getReason() == null ? resolvedStatus.getReasonPhrase() : ex.getReason()
        ));
    }

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<Map<String, Object>> handleIllegalArgument(
            HttpServletRequest request,
            IllegalArgumentException ex) {

        return ResponseEntity.badRequest().body(errorBody(
                request,
                HttpStatus.BAD_REQUEST,
                "Bad Request",
                ex.getMessage()
        ));
    }

    @ExceptionHandler(Exception.class)
    public ResponseEntity<Map<String, Object>> handleUnexpected(
            HttpServletRequest request,
            Exception ex) {
        String incidentId = UUID.randomUUID().toString();
        log.error("Unhandled API error incidentId={} path={}", incidentId, request.getRequestURI(), ex);
        Map<String, Object> body = errorBody(
                request,
                HttpStatus.INTERNAL_SERVER_ERROR,
                "Internal Server Error",
                "Hệ thống gặp lỗi ngoài dự kiến."
        );
        body.put("incidentId", incidentId);
        return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(body);
    }

    private Map<String, Object> errorBody(HttpServletRequest request,
                                          HttpStatus status,
                                          String error,
                                          String message) {
        Map<String, Object> body = new LinkedHashMap<>();
        body.put("timestamp", Instant.now().toString());
        body.put("status", status.value());
        body.put("error", error);
        body.put("message", message);
        body.put("path", request.getRequestURI());
        return body;
    }
}

