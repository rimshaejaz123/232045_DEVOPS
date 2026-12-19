import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting } from '@angular/common/http/testing';
import { AppComponent } from './app.component';

describe('AppComponent', () => {
  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [AppComponent],
      providers: [provideHttpClient(), provideHttpClientTesting()],
    }).compileComponents();
  });

  it('creates the component with the sample form loaded', () => {
    const fixture = TestBed.createComponent(AppComponent);
    fixture.detectChanges();
    expect(fixture.componentInstance).toBeTruthy();
    expect(fixture.componentInstance.form['proto']).toBe('udp');
  });

  it('renders the prevention decision when a result is present', () => {
    const fixture = TestBed.createComponent(AppComponent);
    fixture.componentInstance.result = {
      prediction: 'Exploits',
      blocked: true,
      action: 'Traffic Blocked (Prevention Triggered: Exploits)',
      confidence: 0.83,
      probabilities: { Exploits: 0.83, Normal: 0.17 },
    };
    fixture.detectChanges();
    const text: string = fixture.nativeElement.textContent;
    expect(text).toContain('Exploits');
    expect(text).toContain('Traffic Blocked');
  });
});
