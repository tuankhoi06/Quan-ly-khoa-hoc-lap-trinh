package com.lms.dev.dto;

public record FileUploadResponse(
        String url,
        String fileName,
        String contentType,
        long size
) {
}
