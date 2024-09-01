# Step 1: Build the Angular application
FROM node:18 AS build

# Set working directory
WORKDIR /app

# Copy package.json and package-lock.json
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the application’s source code
COPY angular.json ./
COPY tsconfig*.json ./
COPY src/ src/

# Build the Angular application
RUN npm run build --configuration mining

# Step 2: Serve the application with Nginx
FROM nginx:alpine

# Copy the built Angular files from the previous stage
COPY --from=build /app/dist/mining/browser /usr/share/nginx/html

# Copy custom Nginx configuration if you have one
COPY nginx.conf /etc/nginx/nginx.conf

# Copy SSL certificates and keys
# COPY ssl/nginx.crt /etc/nginx/ssl/nginx.crt
# COPY ssl/nginx.key /etc/nginx/ssl/nginx.key

# Expose ports 80 and 443
EXPOSE 80 443

# Start Nginx server
CMD ["nginx", "-g", "daemon off;"]
