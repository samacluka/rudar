FROM maven:3.9.8-eclipse-temurin-21 AS build

WORKDIR /app

COPY planning/pom.xml ./
COPY planning/src ./src

RUN mvn clean package

FROM openjdk:21-jdk-slim

RUN apt-get update && \
    apt-get upgrade && \
    apt-get install -y tini curl && \
    apt-get clean

WORKDIR /app

COPY --from=build /app/target/planning.jar app.jar

EXPOSE 8080

VOLUME ["/data/pdfs"]

ENTRYPOINT ["tini", "--", "java", "-jar", "app.jar"]
