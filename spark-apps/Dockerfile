FROM bitnami/spark:3.5.0

COPY requirements.txt /opt/spark-apps/
RUN pip install -r /opt/spark-apps/requirements.txt

COPY *.py /opt/spark-apps/

RUN curl -L https://jdbc.postgresql.org/download/postgresql-42.2.23.jar -o /opt/spark/jars/postgresql-42.2.23.jar
RUN curl -L https://github.com/ClickHouse/clickhouse-jdbc/releases/download/v0.3.2/clickhouse-jdbc-0.3.2.jar -o /opt/spark/jars/clickhouse-jdbc-0.3.2.jar