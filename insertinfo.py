import mysql.connector
conn=mysql.connector.connect(host='localhost',user='root',password='12345',database='pythondb')

mycursor=conn.cursor()

sql='insert into student(name,branch,id)values(%s,%s,%s)'

val=[('saad', 'cse', 1), ('sadaf', 'ece', 2), ('zara', 'mech', 3)]
mycursor.executemany(sql,val)
conn.commit()
print(mycursor.rowcount,'records inserted')


'''mysql> use pythondb;
Database changed
mysql> show tables;
+--------------------+
| Tables_in_pythondb |
+--------------------+
| class              |
| student            |
+--------------------+
2 rows in set (0.00 sec)

mysql> select * from class;
+------+--------+------+
| name | branch | id   |
+------+--------+------+
| John | cse    |    1 |
| Jane | ece    |    2 |
| Mike | mech   |    3 |
| John | cse    |    1 |
| Alex | ece    |    2 |
| Mike | mech   |    3 |
+------+--------+------+
6 rows in set (0.00 sec)

mysql> select * from student;
+-------+--------+------+
| name  | branch | id   |
+-------+--------+------+
| saad  | cse    |    1 |
| sadaf | ece    |    2 |
| zara  | mech   |    3 |
+-------+--------+------+
3 rows in set (0.00 sec)

mysql>'''