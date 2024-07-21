# First stage: Build the Spring Boot application
FROM maven:3.9.8-eclipse-temurin-21 AS build

# Set the working directory
WORKDIR /app

# Copy the Maven project files
COPY planning/pom.xml ./
COPY planning/src ./src

# Build the application
RUN mvn clean package

# Second stage: Run the Spring Boot application
FROM openjdk:21-jdk-slim

# Set the working directory
WORKDIR /app

# Copy the JAR file from the build stage
COPY --from=build /app/target/planning.jar app.jar

# Expose port 8080 for the Spring Boot application
EXPOSE 8080

# Define the volume where PDFs will be stored
VOLUME ["/data/pdfs"]

# Run the Spring Boot application
ENTRYPOINT ["java", "-jar", "app.jar"]
