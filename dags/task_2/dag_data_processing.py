from airflow import DAG
from airflow.providers.yandex.operators.yandexcloud_dataproc import (
    DataprocCreateClusterOperator,
    DataprocCreatePysparkJobOperator,
    DataprocDeleteClusterOperator,
)
from datetime import datetime

BUCKET = "call-center-bucket"
SA_ID  = "ajeic69eq72ftcuo4bgj"
SUBNET = "e2l9fl9hmo1qc1pv3hlq"
SSH_KEY = "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDCePM8fvNy2stXNlg6UsAztFO4qMrtkCAiJXC6zWqL3HIDoFdbR9G6AAQt14/TaQWsZ/np6Lzir4D9f3gE1yWd8gUD5Xk5/lYzq9vTOScnpzmSTW77O6XgqMpUL1HZYTlxcF3Qq3EKPwhwBCa1QE/B6fP72HUk8LV9DTk1od+ZOgVjJ+YK6mHFmOBGrqu6nizy5HRntlZ5ls7E2rsw/DotOqG/6yN9+inv2s68vdf9sQXP8Ojio2DQYN2+MYwQsR13FAgASx8Ces9Y34QP4tDW8ZVkFuiXapTzR/AWFBxweaOuLF9XG4jOYRAX4uqK+AoQJCzClsD/YR+t9mLAsZQT firsov179@172.31.105.238-vpn.dhcp.yndx.net"

with DAG(
    dag_id="dataproc_spark_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    create_cluster = DataprocCreateClusterOperator(
        task_id="create_cluster",
        zone="ru-central1-b",
        subnet_id=SUBNET,
        s3_bucket=BUCKET,
        service_account_id=SA_ID,
        ssh_public_keys=SSH_KEY,
        cluster_name="airflow-dataproc-cluster",
        cluster_description="created by airflow",
        cluster_image_version="2.1",
        masternode_resource_preset="s3-c2-m8",
        masternode_disk_type="network-hdd",
        masternode_disk_size=20,
        datanode_resource_preset="s3-c2-m8",
        datanode_disk_type="network-hdd",
        datanode_disk_size=20,
        datanode_count=1,
        services=["SPARK", "YARN", "HDFS"],
    )



    run_spark = DataprocCreatePysparkJobOperator(
        task_id="run_spark_job",
        main_python_file_uri=f"s3a://{BUCKET}/scripts/spark_job.py",
        cluster_id="{{ task_instance.xcom_pull('create_cluster') }}",
    )

    delete_cluster = DataprocDeleteClusterOperator(
        task_id="delete_cluster",
        trigger_rule="all_done",
        cluster_id="{{ task_instance.xcom_pull('create_cluster') }}",
    )

    create_cluster >> run_spark >> delete_cluster