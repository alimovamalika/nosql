
// Задание 3. Все студенты
MATCH (s:Student)
RETURN s;

// Выбранные свойства, сортировка и ограничение
MATCH (s:Student)
RETURN s.name AS student, s.group AS groupName
ORDER BY student
LIMIT 10;

// Задание 4. Одношаговый переход: студент -> курс
MATCH (s:Student)-[:STUDIES]->(c:Course)
RETURN s.name AS student, c.title AS course
ORDER BY student;

// Обратный поиск: курс <- студент
MATCH (c:Course)<-[:STUDIES]-(s:Student)
RETURN c.title AS course, s.name AS student
ORDER BY course, student;

// Двухшаговый путь: преподаватель -> курс <- студент
MATCH (t:Teacher)-[:TEACHES]->(c:Course)<-[:STUDIES]-(s:Student)
RETURN t.name AS teacher, c.title AS course, s.name AS student
ORDER BY course, student;

// Задание 5. Фильтр по строковому свойству
MATCH (s:Student)
WHERE s.group = "IS-24-1"
RETURN s.name AS student, s.group AS groupName;

// Фильтр по числовому свойству
MATCH (c:Course)
WHERE c.credits >= 5
RETURN c.title AS course, c.credits AS credits
ORDER BY credits DESC;

// Задание 6. Изменение свойства узла
MATCH (s:Student {id: 1})
SET s.year = 3
RETURN s;

// Добавление свойства к отношению
MATCH (s:Student {id: 1})-[r:STUDIES]->(c:Course {id: 101})
SET r.semester = 5
RETURN s.name AS student, r.semester AS semester, c.title AS course;

// Задание 7. Безопасное удаление тестового узла
CREATE (:Temp {id: 999, note: "delete-me"});

// Выполни следующим отдельным запросом
MATCH (n:Temp {id: 999})
DETACH DELETE n;

// Проверка удаления: результат должен быть 0
MATCH (n:Temp {id: 999})
RETURN count(n) AS remaining;

// Задание 8. Проверка количества узлов
MATCH (n)
RETURN labels(n) AS labels, count(*) AS total
ORDER BY labels;

// Проверка уникальности идентификаторов студентов
MATCH (s:Student)
WITH s.id AS id, count(*) AS amount
WHERE amount > 1
RETURN id, amount;

// Дополнительное задание: общие курсы студентов
MATCH (a:Student)-[:STUDIES]->(c:Course)<-[:STUDIES]-(b:Student)
WHERE a.id < b.id
RETURN a.name AS firstStudent,
       b.name AS secondStudent,
       collect(DISTINCT c.title) AS sharedCourses;
