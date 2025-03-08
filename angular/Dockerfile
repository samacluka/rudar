FROM node:22 AS build

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY angular.json ./
COPY tsconfig*.json ./
COPY src/ src/
RUN npm run build.prod

# Step 2: Serve the application with Nginx
FROM nginx:alpine

RUN mkdir -p /usr/share/nginx/html/mc
RUN mkdir -p /usr/share/nginx/html/root

COPY --from=build /app/dist/mining/browser /usr/share/nginx/html/mc

COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80 443 5672 3306

CMD ["nginx", "-g", "daemon off;"]
