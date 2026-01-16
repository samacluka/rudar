import { ApplicationConfig, provideZoneChangeDetection } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { routes } from './app.routes';
import { provideToastr } from 'ngx-toastr';
import { provideMarkdown } from 'ngx-markdown';
import { httpHeadersInterceptor } from './interceptors/http-headers.interceptor';
import { httpErrorsInterceptor } from './interceptors/http-errors.interceptor';

// required for toastr - despite being deprecated. 
// will require resolution before upgrading to angular 23
import { provideAnimationsAsync } from '@angular/platform-browser/animations/async';

export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    provideHttpClient(withInterceptors([httpHeadersInterceptor, httpErrorsInterceptor])),
    provideZoneChangeDetection({
      eventCoalescing: true,
      runCoalescing: true
    }),
    provideToastr({
      maxOpened: 4,
      positionClass: 'toast-bottom-right',
      preventDuplicates: true,
      progressBar: true,
      closeButton: true,
      newestOnTop: false
    }),
    provideMarkdown(),
    provideAnimationsAsync()
  ]
};
