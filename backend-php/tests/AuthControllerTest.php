<?php

declare(strict_types=1);

namespace Tests;

use App\AuthController;
use App\Http\Request;
use App\JsonFileStore;
use PHPUnit\Framework\TestCase;

final class AuthControllerTest extends TestCase
{
    private string $directory;
    private AuthController $controller;

    protected function setUp(): void
    {
        $this->directory = sys_get_temp_dir() . '/nids-auth-' . bin2hex(random_bytes(5));
        mkdir($this->directory, 0775, true);
        $this->controller = new AuthController(new JsonFileStore($this->directory));
    }

    protected function tearDown(): void
    {
        foreach (glob($this->directory . '/*') ?: [] as $file) {
            unlink($file);
        }
        rmdir($this->directory);
    }

    public function testRegisterLoginAndIdentityRoundTrip(): void
    {
        $credentials = ['email' => 'Student@Example.com', 'password' => 'secret123'];

        $registered = $this->controller->register(new Request('POST', '/api/auth/register', [], $credentials, []));
        self::assertSame(200, $registered->status);
        $token = (string) $registered->body['token'];
        self::assertNotSame('secret123', $this->passwordHash());

        $me = $this->controller->me(new Request('GET', '/api/me', [], null, ['Authorization' => 'Bearer ' . $token]));
        self::assertSame(200, $me->status);
        self::assertSame('student@example.com', $me->body['email']);

        $loggedIn = $this->controller->login(new Request('POST', '/api/auth/login', [], $credentials, []));
        self::assertSame(200, $loggedIn->status);
        self::assertArrayHasKey('token', $loggedIn->body);
    }

    public function testInvalidCredentialsAreRejected(): void
    {
        $response = $this->controller->login(new Request('POST', '/api/auth/login', [], [
            'email' => 'nobody@example.com',
            'password' => 'wrongpass',
        ], []));

        self::assertSame(401, $response->status);
    }

    private function passwordHash(): string
    {
        $users = (new JsonFileStore($this->directory))->all('users');

        return (string) ($users[0]['password_hash'] ?? '');
    }
}
