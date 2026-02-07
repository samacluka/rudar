# Step 1: Build the MC frontend
FROM node:22 AS mcbuild

WORKDIR /mcapp

COPY ./angular/package*.json ./
COPY ./angular/angular.json ./
COPY ./angular/tsconfig*.json ./
COPY ./angular/src/ src/

RUN npm install
RUN npm run build.prod

# Step 2: Build the public site
FROM node:22 AS psbuild

WORKDIR /psapp

COPY ./publicsite/package*.json ./
COPY ./publicsite/angular.json ./
COPY ./publicsite/tsconfig*.json ./
COPY ./publicsite/src/ src/

RUN npm install
RUN npm run build.prod

# Step 3: Serve the application with Nginx
FROM nginx:alpine

RUN mkdir -p /usr/share/nginx/html/mc
RUN mkdir -p /usr/share/nginx/html/root
RUN mkdir -p /etc/nginx/ssl

COPY --from=mcbuild /mcapp/dist/rudarmc/browser /usr/share/nginx/html/mc
COPY --from=psbuild /psapp/dist/rudarca/browser /usr/share/nginx/html/root

COPY ./nginx/nginx.conf /etc/nginx/nginx.conf
COPY ./nginx/error502.html /usr/share/nginx/html/

COPY ./nginx/entrypoint.sh /usr/local/bin/entrypoint.sh
COPY ./replace_env_vars.sh /usr/local/bin/replace_env_vars.sh

RUN apk add --no-cache bash
RUN chmod +x /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/replace_env_vars.sh

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
CMD ["nginx", "-g", "daemon off;"]
