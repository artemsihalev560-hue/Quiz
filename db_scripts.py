import sqlite3

db_name = 'quiz.sqlite'
conn = None
cursor = None

def open():
    global conn, cursor
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

def close():
    cursor.close()
    conn.close()

def do(query):
    cursor.execute(query)
    conn.commit()

def clear_db():
    ''' удаляет все таблицы '''
    open()
    do('DROP TABLE IF EXISTS quiz_content')
    do('DROP TABLE IF EXISTS question')
    do('DROP TABLE IF EXISTS quiz')
    close()

def create():
    open()
    cursor.execute('PRAGMA foreign_keys=on')
    do('''CREATE TABLE IF NOT EXISTS quiz (
        id INTEGER PRIMARY KEY,
        name VARCHAR)''')
    do('''CREATE TABLE IF NOT EXISTS question (
        id INTEGER PRIMARY KEY,
        question VARCHAR,
        answer VARCHAR,
        wrong1 VARCHAR,
        wrong2 VARCHAR,
        wrong3 VARCHAR)''')
    do('''CREATE TABLE IF NOT EXISTS quiz_content (
        id INTEGER PRIMARY KEY,
        quiz_id INTEGER,
        question_id INTEGER,
        FOREIGN KEY (quiz_id) REFERENCES quiz (id),
        FOREIGN KEY (question_id) REFERENCES question (id))''')
    close()

def fill_quiz():
    quizes = [
        ('Своя игра', ),
        ('Кто хочет стать миллионером?', ),
        ('Самый умный', ),
        ('Эрудит', )
    ]
    open()
    cursor.executemany('INSERT INTO quiz (name) VALUES (?)', quizes)
    conn.commit()
    close()

def fill_questions():
    questions = [
        ('Сколько месяцев в году имеют 28 дней?', 'Все', 'Один', 'Ни одного', 'Два'),
        ('Каким станет зеленый утес, если упадет в Красное море?', 'Мокрым', 'Красным', 'Не изменится', 'Фиолетовым'),
        ('Какой рукой лучше размешивать чай?', 'Ложкой', 'Правой', 'Левой', 'Любой'),
        ('Что не имеет длины, глубины, ширины, высоты, а можно измерить?', 'Время', 'Глупость', 'Море', 'Воздух'),
        ('Когда сетью можно вытянуть воду?', 'Когда вода замерзла', 'Когда нет рыбы', 'Когда уплыла золотая рыбка', 'Когда сеть порвалась'),
        ('Что больше слона и ничего не весит?', 'Тень слона', 'Воздушный шар', 'Парашют', 'Облако'),
        ('Сколько будет 2+2?', '4', '3', '5', '6'),
        ('Какое животное самое большое на Земле?', 'Синий кит', 'Слон', 'Жираф', 'Акула'),
        ('В каком году человек впервые полетел в космос?', '1961', '1957', '1970', '1945'),
        ('Какой газ мы вдыхаем для жизни?', 'Кислород', 'Азот', 'Углекислый газ', 'Водород'),
        ('Столица России?', 'Москва', 'Санкт-Петербург', 'Казань', 'Новосибирск'),
        ('Сколько цветов в радуге?', '7', '5', '6', '8')
    ]
    open()
    cursor.executemany('''INSERT INTO question (question, answer, wrong1, wrong2, wrong3) 
                          VALUES (?, ?, ?, ?, ?)''', questions)
    conn.commit()
    close()

def fill_content():
    open()
    cursor.execute('PRAGMA foreign_keys=on')
    links = [
        (1, 1), (1, 2), (1, 3),
        (2, 4), (2, 5), (2, 6),
        (3, 7), (3, 8), (3, 9),
        (4, 10), (4, 11), (4, 12)
    ]
    cursor.executemany('INSERT INTO quiz_content (quiz_id, question_id) VALUES (?, ?)', links)
    conn.commit()
    close()

def get_question_after(question_id=0, quiz_id=1):
    open()
    query = '''
        SELECT quiz_content.id, question.question, question.answer, question.wrong1, question.wrong2, question.wrong3
        FROM question, quiz_content
        WHERE quiz_content.question_id == question.id
        AND quiz_content.quiz_id == ?
        AND quiz_content.id > ?
        ORDER BY quiz_content.id
    '''
    cursor.execute(query, [quiz_id, question_id])
    result = cursor.fetchone()
    close()
    return result

def get_quizes():
    open()
    cursor.execute('SELECT * FROM quiz ORDER BY id')
    result = cursor.fetchall()
    close()
    return result

def check_answer(q_id, answer):
    open()
    query = '''SELECT question.answer 
               FROM quiz_content, question 
               WHERE quiz_content.id = ? 
               AND quiz_content.question_id = question.id'''
    cursor.execute(query, [str(q_id)])
    result = cursor.fetchone()
    close()
    if result is not None and result[0] == answer:
        return True
    else:
        return False
if __name__ == '__main__':
    clear_db()
    create()
    fill_quiz()
    fill_questions()
    fill_content()