import { ApplicationConfig } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideHttpClient, withInterceptors } from '@angular/common/http';

import { routes } from './app.routes';
import { provideAnimationsAsync } from '@angular/platform-browser/animations/async';
import { provideToastr } from 'ngx-toastr';
import { httpHeadersInterceptor } from './interceptors/http-headers.interceptor';
import { httpErrorsInterceptor } from './interceptors/http-errors.interceptor';

export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    provideHttpClient(withInterceptors([httpHeadersInterceptor, httpErrorsInterceptor])),
    provideAnimationsAsync(),
    provideToastr({
      maxOpened: 4,
      positionClass: 'toast-bottom-right',
      preventDuplicates: false,
      progressBar: true,
      closeButton: true,
      newestOnTop: false
    })
  ]
};
