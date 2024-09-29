import { inject } from '@angular/core';
import { HttpInterceptorFn } from '@angular/common/http';
import { catchError, Observable, throwError } from 'rxjs';
import { ToastrService } from 'ngx-toastr';
import { Router } from '@angular/router';

export const httpErrorsInterceptor: HttpInterceptorFn = (req, next) => {
  const toastr = inject(ToastrService);
  const router = inject(Router);
  return next(req).pipe(
    catchError((err: any, _: Observable<any>) => {
      
      let msg: string = "";
      switch(err?.status){
        case 100: msg = `<h3>100 Continue</h3>`; break;
        case 101: msg = `<h3>101 Switching Protocols</h3>`; break;
        case 102: msg = `<h3>102 Processing</h3>`; break;
        case 103: msg = `<h3>103 Early Hints</h3>`; break;
        case 200: msg = `<h3>200 OK</h3>`; break;
        case 201: msg = `<h3>201 Created</h3>`; break;
        case 202: msg = `<h3>202 Accepted</h3>`; break;
        case 203: msg = `<h3>203 Non-Authoritative Information</h3>`; break;
        case 204: msg = `<h3>204 No Content</h3>`; break;
        case 205: msg = `<h3>205 Reset Content</h3>`; break;
        case 206: msg = `<h3>206 Partial Content</h3>`; break;
        case 207: msg = `<h3>207 Multi-Status</h3>`; break;
        case 208: msg = `<h3>208 Already Reported</h3>`; break;
        case 226: msg = `<h3>226 IM Used</h3>`; break;
        case 300: msg = `<h3>300 Multiple Choices</h3>`; break;
        case 301: msg = `<h3>301 Moved Permanently</h3>`; break;
        case 302: msg = `<h3>302 Moved Temporarily</h3>`; break;
        case 303: msg = `<h3>303 See Other</h3>`; break;
        case 304: msg = `<h3>304 Not Modified</h3>`; break;
        case 307: msg = `<h3>307 Temporary Redirect</h3>`; break;
        case 308: msg = `<h3>308 Permanent Redirect</h3>`; break;
        case 400: msg = `<h3>400 Bad Request</h3>`; break;
        case 401: msg = `<h3>401 Unauthorized</h3>`; break;
        case 402: msg = `<h3>402 Payment Required</h3>`; break;
        case 403: msg = `<h3>403 Forbidden</h3>`; break;
        case 404: msg = `<h3>404 Not Found</h3>`; break;
        case 405: msg = `<h3>405 Method Not Allowed</h3>`; break;
        case 406: msg = `<h3>406 Not Acceptable</h3>`; break;
        case 407: msg = `<h3>407 Proxy Authentication Required</h3>`; break;
        case 408: msg = `<h3>408 Request Timeout</h3>`; break;
        case 409: msg = `<h3>409 Conflict</h3>`; break;
        case 410: msg = `<h3>410 Gone</h3>`; break;
        case 411: msg = `<h3>411 Length Required</h3>`; break;
        case 412: msg = `<h3>412 Precondition Failed</h3>`; break;
        case 413: msg = `<h3>413 Payload Too Large</h3>`; break;
        case 414: msg = `<h3>414 URI Too Long</h3>`; break;
        case 415: msg = `<h3>415 Unsupported Media Type</h3>`; break;
        case 416: msg = `<h3>416 Range Not Satisfiable</h3>`; break;
        case 417: msg = `<h3>417 Expectation Failed</h3>`; break;
        case 418: msg = `<h3>418 I'm a teapot</h3>`; break;
        case 421: msg = `<h3>421 Misdirected Request</h3>`; break;
        case 422: msg = `<h3>422 Unprocessable Entity</h3>`; break;
        case 423: msg = `<h3>423 Locked</h3>`; break;
        case 424: msg = `<h3>424 Failed Dependency</h3>`; break;
        case 425: msg = `<h3>425 Too Early</h3>`; break;
        case 426: msg = `<h3>426 Upgrade Required</h3>`; break;
        case 428: msg = `<h3>428 Precondition Required</h3>`; break;
        case 429: msg = `<h3>429 Too Many Requests</h3>`; break;
        case 431: msg = `<h3>431 Request Header Fields Too Large</h3>`; break;
        case 451: msg = `<h3>451 Unavailable For Legal Reasons</h3>`; break;
        case 500: msg = `<h3>500 Internal Server Error</h3>`; break;
        case 501: msg = `<h3>501 Not Implemented</h3>`; break;
        case 502: msg = `<h3>502 Bad Gateway</h3>`; break;
        case 503: msg = `<h3>503 Service Unavailable</h3>`; break;
        case 504: msg = `<h3>504 Gateway Timeout</h3>`; break;
        case 505: msg = `<h3>505 HTTP Version Not Supported</h3>`; break;
        case 506: msg = `<h3>506 Variant Also Negotiates</h3>`; break;
        case 507: msg = `<h3>507 Insufficient Storage</h3>`; break;
        case 508: msg = `<h3>508 Loop Detected</h3>`; break;
        case 510: msg = `<h3>510 Not Extended</h3>`; break;
        case 511: msg = `<h3>511 Network Authentication Required</h3>`; break;
      }

      if(err?.error?.message){
        msg = err.error.message;
      }

      let title: string = "HTTP ERROR";
      if(err?.status >= 500){
        title = "Server Error";
      } else if(err?.status >= 400){
        title = "Error on Your Part";
      } else if(err?.status > 300){
        title = "Redirecting"
      } else if(err?.status > 200){
        title = "Succses";
      } else if(err?.status > 100){
        title = "Processing";
      }

      toastr.error(msg, title, { enableHtml: true });

      if(err.status == 401){
        return router.navigate(['/login']);
      }

      return throwError(() => err);
    })
  );
};
