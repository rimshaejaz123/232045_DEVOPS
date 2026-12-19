import { Component, inject } from '@angular/core';
import { DecimalPipe, KeyValuePipe } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService, HealthStatus, PredictionResult } from './api.service';
import { CATEGORICAL_FIELDS, NUMERIC_FIELDS, SAMPLE } from './features';

@Component({
  selector: 'app-root',
  imports: [FormsModule, KeyValuePipe, DecimalPipe],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css',
})
export class AppComponent {
  private readonly api = inject(ApiService);

  numericFields = NUMERIC_FIELDS;
  categoricalFields = CATEGORICAL_FIELDS;
  form: Record<string, number | string> = { ...SAMPLE };

  isDemo = !['localhost', '127.0.0.1'].includes(window.location.hostname);
  loading = false;
  result: PredictionResult | null = null;
  error = '';
  health: HealthStatus | null = null;
  email = '';
  password = '';
  token = '';
  message = '';

  constructor() {
    this.checkHealth();
  }

  checkHealth(): void {
    this.api.health().subscribe({
      next: (status) => (this.health = status),
      error: () => (this.health = null),
    });
  }

  loadSample(): void {
    this.form = { ...SAMPLE };
  }

  predict(): void {
    this.loading = true;
    this.result = null;
    this.error = '';
    this.api.predict(this.form).subscribe({
      next: (result) => {
        this.result = result;
        this.loading = false;
      },
      error: (error) => {
        this.loading = false;
        this.error = error?.error?.error ?? 'PHP API not reachable. Start the stack with docker compose up -d --build.';
      },
    });
  }

  login(): void {
    this.message = '';
    this.api.login(this.email, this.password).subscribe({
      next: (response) => {
        this.token = String(response['token'] ?? '');
        this.message = this.token ? 'Logged in — bearer token stored for result submission.' : 'Login failed.';
      },
      error: () => (this.message = 'Login failed. Register the account first.'),
    });
  }

  register(): void {
    this.message = '';
    this.api.register(this.email, this.password).subscribe({
      next: (response) => {
        this.token = String(response['token'] ?? '');
        this.message = 'Account created and session established.';
      },
      error: (error) => (this.message = error?.error?.error ?? 'Registration failed.'),
    });
  }

  submitResult(): void {
    if (!this.result) {
      this.message = 'Run a prediction before submitting the result.';
      return;
    }
    this.api.submitResult(this.result, this.token).subscribe({
      next: () => (this.message = 'Result submitted and verified by the PHP API.'),
      error: () => (this.message = 'Result submission failed.'),
    });
  }
}
