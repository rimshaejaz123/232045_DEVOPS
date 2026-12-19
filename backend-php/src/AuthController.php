<?php

declare(strict_types=1);

namespace App;

use App\Http\Request;
use App\Http\Response;

/** User/session workflows: register, login, and bearer-token identity. */
final class AuthController
{
    public function __construct(private readonly JsonFileStore $store)
    {
    }

    public function register(Request $request): Response
    {
        $email = strtolower(trim((string) $request->input('email', '')));
        $password = (string) $request->input('password', '');

        if (filter_var($email, FILTER_VALIDATE_EMAIL) === false || strlen($password) < 6) {
            return Response::error(422, 'A valid email and a password of at least 6 characters are required');
        }

        foreach ($this->store->all('users') as $user) {
            if (($user['email'] ?? '') === $email) {
                return Response::error(409, 'Email already registered');
            }
        }

        $user = $this->store->append('users', [
            'email' => $email,
            'password_hash' => password_hash($password, PASSWORD_DEFAULT),
            'created_at' => date(DATE_ATOM),
        ]);

        $token = $this->issueToken($email);

        return Response::ok([
            'token' => $token,
            'user' => ['id' => $user['id'], 'email' => $email],
        ]);
    }

    public function login(Request $request): Response
    {
        $email = strtolower(trim((string) $request->input('email', '')));
        $password = (string) $request->input('password', '');

        foreach ($this->store->all('users') as $user) {
            if (($user['email'] ?? '') === $email
                && password_verify($password, (string) ($user['password_hash'] ?? ''))) {
                return Response::ok([
                    'token' => $this->issueToken($email),
                    'user' => ['id' => $user['id'], 'email' => $email],
                ]);
            }
        }

        return Response::error(401, 'Invalid credentials');
    }

    public function me(Request $request): Response
    {
        $email = $this->currentEmail($request);
        if ($email === null) {
            return Response::error(401, 'Bearer token required or invalid');
        }

        return Response::ok(['email' => $email, 'authenticated' => true]);
    }

    public function currentEmail(Request $request): ?string
    {
        $token = $this->token($request);
        if ($token === '') {
            return null;
        }

        foreach ($this->store->all('sessions') as $session) {
            if (($session['token'] ?? '') === $token) {
                return (string) ($session['email'] ?? '');
            }
        }

        return null;
    }

    private function issueToken(string $email): string
    {
        $token = bin2hex(random_bytes(24));
        $this->store->append('sessions', ['token' => $token, 'email' => $email, 'created_at' => date(DATE_ATOM)]);

        return $token;
    }

    private function token(Request $request): string
    {
        $header = $request->header('Authorization');
        if (stripos($header, 'Bearer ') === 0) {
            return trim(substr($header, 7));
        }

        return (string) $request->input('token', '');
    }
}
