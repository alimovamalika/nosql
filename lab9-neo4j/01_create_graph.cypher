
 // Лабораторная работа №9
 // Вариант 1: Университет

// 1. Ограничения уникальности
CREATE CONSTRAINT student_id_unique IF NOT EXISTS
FOR (s:Student) REQUIRE s.id IS UNIQUE;

CREATE CONSTRAINT course_id_unique IF NOT EXISTS
FOR (c:Course) REQUIRE c.id IS UNIQUE;

CREATE CONSTRAINT teacher_id_unique IF NOT EXISTS
FOR (t:Teacher) REQUIRE t.id IS UNIQUE;

// 2. Создание студентов
MERGE (s1:Student {id: 1})
SET s1.name = "Aibek", s1.group = "IS-24-1", s1.year = 3;

MERGE (s2:Student {id: 2})
SET s2.name = "Aliya", s2.group = "IS-24-1", s2.year = 3;

MERGE (s3:Student {id: 3})
SET s3.name = "Damir", s3.group = "IS-24-2", s3.year = 3;

MERGE (s4:Student {id: 4})
SET s4.name = "Madina", s4.group = "IS-24-2", s4.year = 2;

// 3. Создание курсов
MERGE (c1:Course {id: 101})
SET c1.title = "NoSQL", c1.credits = 5, c1.semester = 5;

MERGE (c2:Course {id: 102})
SET c2.title = "Algorithms", c2.credits = 4, c2.semester = 4;

MERGE (c3:Course {id: 103})
SET c3.title = "Databases", c3.credits = 5, c3.semester = 5;

MERGE (c4:Course {id: 104})
SET c4.title = "Programming", c4.credits = 6, c4.semester = 3;

// 4. Создание преподавателей
MERGE (t1:Teacher {id: 201})
SET t1.name = "Instructor A", t1.department = "IT", t1.experience = 8;

MERGE (t2:Teacher {id: 202})
SET t2.name = "Instructor B", t2.department = "CS", t2.experience = 6;

MERGE (t3:Teacher {id: 203})
SET t3.name = "Instructor C", t3.department = "IT", t3.experience = 10;

MERGE (t4:Teacher {id: 204})
SET t4.name = "Instructor D", t4.department = "SE", t4.experience = 5;

// 5. Связи студентов с курсами: 8 отношений
MATCH (s:Student {id: 1}), (c:Course {id: 101})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 1}), (c:Course {id: 103})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 2}), (c:Course {id: 101})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 2}), (c:Course {id: 102})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 3}), (c:Course {id: 102})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 3}), (c:Course {id: 104})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 4}), (c:Course {id: 103})
MERGE (s)-[:STUDIES]->(c);

MATCH (s:Student {id: 4}), (c:Course {id: 104})
MERGE (s)-[:STUDIES]->(c);

// 6. Связи преподавателей с курсами: 7 отношений
MATCH (t:Teacher {id: 201}), (c:Course {id: 101})
MERGE (t)-[:TEACHES]->(c);

MATCH (t:Teacher {id: 201}), (c:Course {id: 103})
MERGE (t)-[:TEACHES]->(c);

MATCH (t:Teacher {id: 202}), (c:Course {id: 102})
MERGE (t)-[:TEACHES]->(c);

MATCH (t:Teacher {id: 202}), (c:Course {id: 104})
MERGE (t)-[:TEACHES]->(c);

MATCH (t:Teacher {id: 203}), (c:Course {id: 101})
MERGE (t)-[:TEACHES]->(c);

MATCH (t:Teacher {id: 203}), (c:Course {id: 104})
MERGE (t)-[:TEACHES]->(c);

MATCH (t:Teacher {id: 204}), (c:Course {id: 103})
MERGE (t)-[:TEACHES]->(c);
