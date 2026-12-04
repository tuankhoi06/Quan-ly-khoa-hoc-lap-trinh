package com.lms.dev.service;

import com.lms.dev.entity.StoredFile;
import com.lms.dev.repository.StoredFileRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.server.ResponseStatusException;

import java.io.IOException;
import java.util.Set;
import java.util.UUID;

@Service
@RequiredArgsConstructor
public class StoredFileService {

    private static final long MAX_IMAGE_SIZE = 5L * 1024 * 1024;
    private static final long MAX_DOCUMENT_SIZE = 15L * 1024 * 1024;
    private static final Set<String> IMAGE_TYPES = Set.of(
            "image/jpeg", "image/png", "image/webp", "image/gif"
    );

    private final StoredFileRepository storedFileRepository;

    @Transactional
    public StoredFile storeImage(MultipartFile file) {
        byte[] data = readAndValidateBasic(file, MAX_IMAGE_SIZE);
        String contentType = normalizedContentType(file);
        if (!IMAGE_TYPES.contains(contentType) || !hasValidImageSignature(data, contentType)) {
            throw new ResponseStatusException(
                    HttpStatus.BAD_REQUEST,
                    "Chỉ chấp nhận ảnh JPG, PNG, WEBP hoặc GIF."
            );
        }
        return save(file, contentType, data);
    }

    @Transactional
    public StoredFile storePdf(MultipartFile file) {
        byte[] data = readAndValidateBasic(file, MAX_DOCUMENT_SIZE);
        String contentType = normalizedContentType(file);
        if (!"application/pdf".equals(contentType) || !startsWith(data, "%PDF-".getBytes())) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Tệp tài liệu phải là PDF hợp lệ.");
        }
        return save(file, contentType, data);
    }

    @Transactional(readOnly = true)
    public StoredFile get(UUID fileId) {
        return storedFileRepository.findById(fileId)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy tệp."));
    }

    @Transactional
    public void delete(UUID fileId) {
        if (!storedFileRepository.existsById(fileId)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Không tìm thấy tệp.");
        }
        storedFileRepository.deleteById(fileId);
    }

    private byte[] readAndValidateBasic(MultipartFile file, long maxSize) {
        if (file == null || file.isEmpty()) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Vui lòng chọn tệp để tải lên.");
        }
        if (file.getSize() > maxSize) {
            throw new ResponseStatusException(
                    HttpStatus.PAYLOAD_TOO_LARGE,
                    "Tệp vượt quá dung lượng cho phép."
            );
        }
        try {
            return file.getBytes();
        } catch (IOException ex) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Không thể đọc tệp tải lên.", ex);
        }
    }

    private StoredFile save(MultipartFile file, String contentType, byte[] data) {
        StoredFile storedFile = new StoredFile();
        storedFile.setFileName(sanitizeFileName(file.getOriginalFilename()));
        storedFile.setContentType(contentType);
        storedFile.setSize(data.length);
        storedFile.setData(data);
        return storedFileRepository.save(storedFile);
    }

    private String normalizedContentType(MultipartFile file) {
        return file.getContentType() == null ? "application/octet-stream" : file.getContentType().toLowerCase();
    }

    private String sanitizeFileName(String originalName) {
        String fileName = originalName == null || originalName.isBlank() ? "file" : originalName;
        fileName = fileName.replace("\\", "/");
        fileName = fileName.substring(fileName.lastIndexOf('/') + 1);
        return fileName.replaceAll("[\\r\\n\\\"]", "_");
    }

    private boolean hasValidImageSignature(byte[] data, String contentType) {
        return switch (contentType) {
            case "image/jpeg" -> data.length >= 3
                    && unsigned(data[0]) == 0xFF && unsigned(data[1]) == 0xD8 && unsigned(data[2]) == 0xFF;
            case "image/png" -> data.length >= 8
                    && unsigned(data[0]) == 0x89 && data[1] == 0x50 && data[2] == 0x4E && data[3] == 0x47
                    && data[4] == 0x0D && data[5] == 0x0A && data[6] == 0x1A && data[7] == 0x0A;
            case "image/gif" -> startsWith(data, "GIF87a".getBytes()) || startsWith(data, "GIF89a".getBytes());
            case "image/webp" -> data.length >= 12
                    && matchesAt(data, 0, "RIFF".getBytes()) && matchesAt(data, 8, "WEBP".getBytes());
            default -> false;
        };
    }

    private boolean startsWith(byte[] data, byte[] prefix) {
        return matchesAt(data, 0, prefix);
    }

    private boolean matchesAt(byte[] data, int offset, byte[] expected) {
        if (data.length < offset + expected.length) {
            return false;
        }
        for (int index = 0; index < expected.length; index++) {
            if (data[offset + index] != expected[index]) {
                return false;
            }
        }
        return true;
    }

    private int unsigned(byte value) {
        return value & 0xFF;
    }
}
