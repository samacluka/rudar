import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { AuthService } from '../services/auth.service';

export const authGuard: CanActivateFn = (route, state) => {
  const authService = inject(AuthService);
  const router = inject(Router);

  const isLoggedIn = authService.isLoggedIn();
  const goingToLoginPage = route.routeConfig.path === "login";

  if(isLoggedIn && goingToLoginPage){
    return router.navigate(['reports']);
  }
  else if(!isLoggedIn && !goingToLoginPage){
    return router.navigate(['login'], {queryParams: { next: route.routeConfig.path }});
  }

  return true;
};
