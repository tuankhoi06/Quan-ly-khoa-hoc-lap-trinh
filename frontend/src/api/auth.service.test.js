import { authService } from './auth.service';

describe('authService', () => {
  beforeEach(() => {
    localStorage.clear();
    global.fetch = jest.fn();
  });

  afterEach(() => {
    jest.restoreAllMocks();
  });

  test('stores the authenticated session after login', async () => {
    global.fetch.mockResolvedValue({
      ok: true,
      json: async () => ({
        data: {
          token: 'signed-token',
          id: 'user-id',
          email: 'student@example.com',
          name: 'Student',
          role: 'ROLE_USER',
        },
      }),
    });

    const result = await authService.login('student@example.com', 'strong-password');

    expect(result.success).toBe(true);
    expect(localStorage.getItem('token')).toBe('signed-token');
    expect(localStorage.getItem('role')).toBe('ROLE_USER');
    expect(global.fetch).toHaveBeenCalledWith(
      expect.stringContaining('/api/auth/login'),
      expect.objectContaining({ method: 'POST' })
    );
  });

  test('does not create a session when credentials are rejected', async () => {
    global.fetch.mockResolvedValue({
      ok: false,
      json: async () => ({ message: 'Thông tin xác thực không hợp lệ.' }),
    });

    const result = await authService.login('student@example.com', 'wrong-password');

    expect(result.success).toBe(false);
    expect(localStorage.getItem('token')).toBeNull();
  });
});
