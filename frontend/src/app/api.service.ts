import { Injectable, inject } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface PredictionResult {
  prediction: string;
  blocked: boolean;
  action: string;
  confidence: number;
  probabilities: Record<string, number>;
  result_id?: number;
}

export interface HealthStatus {
  status: string;
  service: string;
  ml_service: { status?: string; error?: string };
}

export interface CatalogRecord {
  id: number;
  record: Record<string, string>;
}

/** Talks only to the PHP tier; the PHP tier orchestrates the Python ML service. */
@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);
  private readonly base = '/api';

  health(): Observable<HealthStatus> {
    return this.http.get<HealthStatus>('/health');
  }

  predict(payload: Record<string, number | string>): Observable<PredictionResult> {
    return this.http.post<PredictionResult>(`${this.base}/predict`, payload);
  }

  records(limit = 20): Observable<{ count: number; records: Record<string, string>[] }> {
    return this.http.get<{ count: number; records: Record<string, string>[] }>(
      `${this.base}/records?limit=${limit}`,
    );
  }

  register(email: string, password: string): Observable<Record<string, unknown>> {
    return this.http.post<Record<string, unknown>>(`${this.base}/auth/register`, { email, password });
  }

  login(email: string, password: string): Observable<Record<string, unknown>> {
    return this.http.post<Record<string, unknown>>(`${this.base}/auth/login`, { email, password });
  }

  me(token: string): Observable<Record<string, unknown>> {
    return this.http.get<Record<string, unknown>>(`${this.base}/me`, {
      headers: new HttpHeaders({ Authorization: `Bearer ${token}` }),
    });
  }

  submitResult(result: PredictionResult, token = ''): Observable<Record<string, unknown>> {
    return this.http.post<Record<string, unknown>>(`${this.base}/results`, result, {
      headers: token ? new HttpHeaders({ Authorization: `Bearer ${token}` }) : undefined,
    });
  }
}
