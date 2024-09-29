import { inject } from '@angular/core';
import { HttpHeaders, HttpInterceptorFn } from '@angular/common/http';
import { AuthService } from '../services/auth.service';

export const httpHeadersInterceptor: HttpInterceptorFn = (req, next) => {
  const authService = inject(AuthService);

  const loggedIn = authService.isLoggedIn();
  const loggingIn = req.url.indexOf(authService.loginRoute) !== -1;

  if(loggedIn && !loggingIn) {
    const keys: string[] = req.headers.keys();
    let headers: {[key: string]: string} = {};
    for(const key of keys){
      if(!!req.headers.get(key)){
        headers[key] = req.headers.get(key);
      }
    }

    const token: string = authService.getToken();
    req = req.clone({
      headers: new HttpHeaders({
        ...headers,
        'Authorization': `Bearer ${token}`
      })
    });
  }

  return next(req);
};
