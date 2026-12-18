import psycopg2
import csv


def fill_table_from_csv(table_name, file_name):
    conn = psycopg2.connect(
        dbname= 'north',
        user= 'postgres',
        password= 'vlAd2oo2$',
        port= '5432',
        host= 'localhost'
    )

    cursor = conn.cursor()
    cursor.execute("SET LOCAL DateStyle TO 'ISO, MDY'")

    with open(file_name) as csvfile:
        csv_reader = csv.reader(csvfile)
        header = next(csv_reader)
        for row in csv_reader:
            query = f"INSERT INTO {table_name} ({', '.join(header)}) VALUES ({', '.join(['%s'] * len(row))})"
            cursor.execute(query, row)

    conn.commit()
    cursor.close()
    conn.close()


def main():
    fill_table_from_csv('customers', r'north_data\customers_data.csv')
    fill_table_from_csv('employees', r'north_data\employees_data.csv')
    fill_table_from_csv('orders', r'north_data\orders_data.csv')


if __name__ == '__main__':
    main()