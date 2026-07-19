from datetime import datetime, timedelta
import random
import time

from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import pymysql

# InfluxDBの設定
url = "http://influxdb:8086"
token = "hTug2JwvOCCp4tYVZiDgoyRIfFZP-bjWjJrKcVJTbiPvQREQ7jUch00CQvRkyzH8WObup1JtNyxTfmYryZA9WQ=="
org = "u1org"
bucket = "u1db"

# データベース接続情報
DB_HOST = 'mariadb'  # MariaDBのホスト名
DB_USER = 'user'       # ユーザー名
DB_PASSWORD = 'rdbpass'  # パスワード
DB_NAME = 'sensor_data'  # データベース名

# InfluxDBクライアントの初期化
def create_bucket():
    client = InfluxDBClient(url=url, token=token, org=org)
    write_api = client.write_api(write_options=SYNCHRONOUS)

    # ダミーデータ投入ループ
    for i in range(1000):
        temperature = random.uniform(20.0, 30.0)  # 温度データ
        humidity = random.uniform(40.0, 60.0)     # 湿度データ

        point = Point("sensor_data") \
            .tag("sensor_id", f"sensor_{i % 10}") \
            .field("temperature", temperature) \
            .field("humidity", humidity) \
            .time(time.time_ns())

        write_api.write(bucket=bucket, record=point)
        print(f"Inserted: Temperature={temperature}, Humidity={humidity}")
        time.sleep(5)  # 1秒ごとにデータ投入

    client.close()

# ダミーデータを挿入する関数
def insert_dummy_measurements():
    # MariaDBに接続
    connection = pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor
    )
    print("Database connection successful.")

    def execute_query(query, params=None):
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            connection.commit()
    try:
        # テーブル作成
        execute_query("DROP TABLE IF EXISTS measurements;")
        execute_query("""
        CREATE TABLE measurements (
            id INT AUTO_INCREMENT PRIMARY KEY,
            sensor_id INT NOT NULL,
            measurement_time DATETIME NOT NULL,
            value DECIMAL(10, 2) NOT NULL,
            unit VARCHAR(10) DEFAULT 'C',
            description VARCHAR(255)
        );
        """)
        print("Table created successfully.")

        # ダミーデータを生成して挿入
        insert_query = """
        INSERT INTO measurements (sensor_id, measurement_time, value, unit, description)
        VALUES (%s, %s, %s, %s, %s);
        """
        sensor_ids = [1, 2, 3]  # センサーIDの例
        unit = 'C'
        
        # 現在時刻を基準にランダムな時間と値を生成
        base_time = datetime.now()
        def deltas():
            delta = 0
            while True:
                delta += random.randint(0, 3) # 1〜3秒のランダムな時間差
                yield delta
        delta_gen = deltas()
        dummy_data = [
            (
                random.choice(sensor_ids),
                base_time + timedelta(seconds=next(delta_gen)),
                round(random.uniform(15.0, 30.0), 2),
                unit,
                'Outdoor temperature'
            )
            for _ in range(1000 * len(sensor_ids) )  # センサーあたり平均1000件
        ]

        # データを挿入
        with connection.cursor() as cursor:
            cursor.executemany(insert_query, dummy_data)
            connection.commit()

        print(f"{len(dummy_data)} rows of dummy data inserted successfully.")

    except pymysql.MySQLError as e:
        print(f"Error: {e}")
    finally:
        if connection:
            connection.close()
            print("Database connection closed.")

# スクリプト実行
if __name__ == "__main__":
    #create_bucket()
    insert_dummy_measurements()
