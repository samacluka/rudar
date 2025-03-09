FROM node:22 AS build

WORKDIR /app

COPY ./angular/package*.json ./
RUN npm install

COPY ./angular/angular.json ./
COPY ./angular/tsconfig*.json ./
COPY ./angular/src/ src/
RUN npm run build.prod

# Step 2: Serve the application with Nginx
FROM nginx:alpine

RUN mkdir -p /usr/share/nginx/html/mc
RUN mkdir -p /usr/share/nginx/html/root

COPY --from=build /app/dist/mining/browser /usr/share/nginx/html/mc

COPY ./angular/nginx.conf /etc/nginx/nginx.conf

RUN apk add --no-cache bash
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh
RUN chmod +x /usr/local/bin/replace_env_vars.sh
RUN /usr/local/bin/replace_env_vars.sh /etc/nginx/nginx.conf

CMD ["nginx", "-g", "daemon off;"]
