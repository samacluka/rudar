FROM node:22 AS build

WORKDIR /app

COPY ./angular/package*.json ./
COPY ./angular/angular.json ./
COPY ./angular/tsconfig*.json ./
COPY ./angular/src/ src/

RUN npm install
RUN npm run build.prod

# Step 2: Serve the application with Nginx
FROM nginx:alpine

RUN mkdir -p /usr/share/nginx/html/mc
RUN mkdir -p /usr/share/nginx/html/root

COPY --from=build /app/dist/rudarmc/browser /usr/share/nginx/html/mc

COPY ./angular/nginx.conf /etc/nginx/nginx.conf
COPY ./angular/error502.html /usr/share/nginx/html/

COPY ./angular/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh

RUN apk add --no-cache bash
RUN chmod +x /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/replace_env_vars.sh

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["nginx", "-g", "daemon off;"]
