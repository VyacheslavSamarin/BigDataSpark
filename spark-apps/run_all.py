#!/usr/bin/env python3

import subprocess
import sys
import time

def run_command(command):
    print(f"Выполняется команда: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Ошибка при выполнении команды: {result.stderr}")
        return False
    else:
        print(f"Результат: {result.stdout}")
        return True

def main():
    print("Запуск ETL процесса и создания отчетов")
    
    print("\n1. Запуск ETL-пайплайна...")
    if not run_command("spark-submit --jars /opt/spark/jars/postgresql-42.2.23.jar etl_pipeline.py"):
        print("Ошибка при выполнении ETL-пайплайна")
        sys.exit(1)
    
    print("\nETL-пайплайн успешно завершен")
    time.sleep(5)
    
    print("\n2. Запуск создания отчетов в ClickHouse...")
    if not run_command("spark-submit --jars /opt/spark/jars/postgresql-42.2.23.jar,/opt/spark/jars/clickhouse-jdbc-0.3.2.jar clickhouse_reports.py"):
        print("Ошибка при создании отчетов в ClickHouse")
        sys.exit(1)
    
    print("\nСоздание отчетов в ClickHouse успешно завершено")
    print("\nВсе процессы успешно завершены!")

if __name__ == "__main__":
    main()