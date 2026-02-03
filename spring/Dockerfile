FROM maven:3.9.8-eclipse-temurin-21 AS build

WORKDIR /app

COPY ./spring/missioncontrol/pom.xml ./
COPY ./spring/missioncontrol/src ./src

RUN mvn clean package

FROM eclipse-temurin:21-jre-ubi10-minimal

RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends tini curl && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY --from=build /app/target/missioncontrol.jar app.jar

VOLUME ["/data/pdfs", "/data/lucene"]

ENTRYPOINT ["tini", "--", "java", "-jar", "app.jar"]