# ETL-процессы — Практическая работа, Модуль 4

**Студент:** Фирсов Федор  
**Дисциплина:** ETL-процессы  

---

## Задание 1. Yandex Data Transfer: YDB → Object Storage

Поднял YDB (`call-center-data`), нагенерил 500 000 строк (~30 MB) и залил их в `transactions_v2` через Python SDK. Потом настроил трансфер YDB → Object Storage — всё доехало в бакет `call-center-bucket`.

**Результат:** [output/task_1/part-1781345564-c21f969b.00000.csv](output/task_1/part-1781345564-c21f969b.00000.csv)

![Трансфер завершён](img/task_1/image.png)

![Файлы в бакете](img/task_1/image2.png)

---

## Задание 2. Yandex Data Processing + Apache Airflow

Сгенерил `applications.csv` — 500 000 заявок, ~50 MB. Поднял кластер Data Processing, прогнал PySpark-агрегацию и записал результат в Parquet. В Managed Airflow собрал DAG:

```
create_cluster → run_spark_job → delete_cluster
```

**Результат:** [output/task_2/part-00000-0d07fc79-c476-4793-8de3-9226e50f273d-c000.snappy.parquet](output/task_2/part-00000-0d07fc79-c476-4793-8de3-9226e50f273d-c000.snappy.parquet)

![DAG выполнен успешно](img/task_2/image.png)

![PySpark задание Done](img/task_2/image2.png)

![Parquet в бакете](img/task_2/image3.png)

---

## Задание 3. Apache Kafka + PySpark

Поднял Kafka с топиком `loan-applications`, залил туда 100 000 JSON-сообщений (~20 MB) через producer. PySpark читает топик, разворачивает вложенный JSON в плоский вид и пишет в Parquet.

**Результат:** [output/task_3/part-00000-55c434f8-1f56-4068-a0ed-3cc7c84834a1-c000.snappy.parquet](output/task_3/part-00000-55c434f8-1f56-4068-a0ed-3cc7c84834a1-c000.snappy.parquet)

![Producer отправил сообщения](img/task_3/image.png)

![PySpark Kafka Done](img/task_3/image2.png)

---

## Задание 4. Визуализация в Yandex DataLens

Подключился к YDB, собрал датасет из `transactions_v2` и дашборд с тремя чартами:

- Звонки по регионам (столбчатая)
- Распределение по типу кампании (круговая)
- Средняя длительность звонка по статусу (столбчатая)

![Дашборд DataLens](img/task_4/image.png)
