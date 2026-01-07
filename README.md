# Mission Control
This is an ETL (Extract Transform Load) management tool.

This monolith repository contains everything required to bring the system to life. Using _Docker Compose_ the various components can be launched independently. Once all components are running you can expect to manage the ETL process via a fully loaded web application and analyze the results using _Apache Superset_, all while a distributed network of worker nodes processes furhter ETL processes.

## Usage
To learn how to use this system refer to [usage documentation](./docs/usage/usage.md).

## Technical
To learn about the technical side of this application refer to the [technical documentation](./docs/technical/technical.md).