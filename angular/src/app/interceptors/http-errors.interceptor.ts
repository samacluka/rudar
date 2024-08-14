import { inject } from '@angular/core';
import { HttpInterceptorFn } from '@angular/common/http';
import { catchError, throwError } from 'rxjs';
import { ToastrService } from 'ngx-toastr';

export const httpErrorsInterceptor: HttpInterceptorFn = (req, next) => {
  const toastr = inject(ToastrService);
  return next(req).pipe(
    catchError((err) => {
      let title: string = "HTTP ERROR";
      let msg: string = "";

      switch(err.status){
        case 100: msg = `<h1>100 Continue</h1>`; break;
        case 101: msg = `<h1>101 Switching Protocols</h1>`; break;
        case 102: msg = `<h1>102 Processing</h1>`; break;
        case 103: msg = `<h1>103 Early Hints</h1>`; break;
        case 200: msg = `<h1>200 OK</h1>`; break;
        case 201: msg = `<h1>201 Created</h1>`; break;
        case 202: msg = `<h1>202 Accepted</h1>`; break;
        case 203: msg = `<h1>203 Non-Authoritative Information</h1>`; break;
        case 204: msg = `<h1>204 No Content</h1>`; break;
        case 205: msg = `<h1>205 Reset Content</h1>`; break;
        case 206: msg = `<h1>206 Partial Content</h1>`; break;
        case 207: msg = `<h1>207 Multi-Status</h1>`; break;
        case 208: msg = `<h1>208 Already Reported</h1>`; break;
        case 226: msg = `<h1>226 IM Used</h1>`; break;
        case 300: msg = `<h1>300 Multiple Choices</h1>`; break;
        case 301: msg = `<h1>301 Moved Permanently</h1>`; break;
        case 302: msg = `<h1>302 Moved Temporarily</h1>`; break;
        case 303: msg = `<h1>303 See Other</h1>`; break;
        case 304: msg = `<h1>304 Not Modified</h1>`; break;
        case 307: msg = `<h1>307 Temporary Redirect</h1>`; break;
        case 308: msg = `<h1>308 Permanent Redirect</h1>`; break;
        case 400: msg = `<h1>400 Bad Request</h1>`; break;
        case 401: msg = `<h1>401 Unauthorized</h1>`; break;
        case 402: msg = `<h1>402 Payment Required</h1>`; break;
        case 403: msg = `<h1>403 Forbidden</h1>`; break;
        case 404: msg = `<h1>404 Not Found</h1>`; break;
        case 405: msg = `<h1>405 Method Not Allowed</h1>`; break;
        case 406: msg = `<h1>406 Not Acceptable</h1>`; break;
        case 407: msg = `<h1>407 Proxy Authentication Required</h1>`; break;
        case 408: msg = `<h1>408 Request Timeout</h1>`; break;
        case 409: msg = `<h1>409 Conflict</h1>`; break;
        case 410: msg = `<h1>410 Gone</h1>`; break;
        case 411: msg = `<h1>411 Length Required</h1>`; break;
        case 412: msg = `<h1>412 Precondition Failed</h1>`; break;
        case 413: msg = `<h1>413 Payload Too Large</h1>`; break;
        case 414: msg = `<h1>414 URI Too Long</h1>`; break;
        case 415: msg = `<h1>415 Unsupported Media Type</h1>`; break;
        case 416: msg = `<h1>416 Range Not Satisfiable</h1>`; break;
        case 417: msg = `<h1>417 Expectation Failed</h1>`; break;
        case 418: msg = `<h1>418 I'm a teapot</h1>`; break;
        case 421: msg = `<h1>421 Misdirected Request</h1>`; break;
        case 422: msg = `<h1>422 Unprocessable Entity</h1>`; break;
        case 423: msg = `<h1>423 Locked</h1>`; break;
        case 424: msg = `<h1>424 Failed Dependency</h1>`; break;
        case 425: msg = `<h1>425 Too Early</h1>`; break;
        case 426: msg = `<h1>426 Upgrade Required</h1>`; break;
        case 428: msg = `<h1>428 Precondition Required</h1>`; break;
        case 429: msg = `<h1>429 Too Many Requests</h1>`; break;
        case 431: msg = `<h1>431 Request Header Fields Too Large</h1>`; break;
        case 451: msg = `<h1>451 Unavailable For Legal Reasons</h1>`; break;
        case 500: msg = `<h1>500 Internal Server Error</h1>`; break;
        case 501: msg = `<h1>501 Not Implemented</h1>`; break;
        case 502: msg = `<h1>502 Bad Gateway</h1>`; break;
        case 503: msg = `<h1>503 Service Unavailable</h1>`; break;
        case 504: msg = `<h1>504 Gateway Timeout</h1>`; break;
        case 505: msg = `<h1>505 HTTP Version Not Supported</h1>`; break;
        case 506: msg = `<h1>506 Variant Also Negotiates</h1>`; break;
        case 507: msg = `<h1>507 Insufficient Storage</h1>`; break;
        case 508: msg = `<h1>508 Loop Detected</h1>`; break;
        case 510: msg = `<h1>510 Not Extended</h1>`; break;
        case 511: msg = `<h1>511 Network Authentication Required</h1>`; break;
      }

      if(!!err && !!err.error && !!err.error.message){
        msg = err.error.message;
      }

      toastr.error(msg, title, { enableHtml: true });
      return throwError(err);
    })
  );
};
