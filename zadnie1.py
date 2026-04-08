class User:
    def __init__(self, name):
        # инициализируем имя пользователя
        self.name = name

    def send_message(self, user, message):
        #отправки сообщения другому объекту User
        print(f"Пользователь {self.name} отправил сообщение {user.name}: {message}")

    def post(self, message):
        #публикации поста на своей стене
        print(f"Пользователь {self.name} опубликовал пост на своей стене: {message}")

    def info(self):
        #возвращает пустую строку
        return ""

    def describe(self):
        #Выводит имя и доп. информацию
        additional_info = self.info()
        print(f"Имя: {self.name}{f', {additional_info}' if additional_info else ''}")


class Person(User):
    def __init__(self, name, birth_date):
        #вызываем конструктор базового класса и сохраняем дату рождения
        super().__init__(name)
        self.birth_date = birth_date

    def info(self):
        #метод для вывода даты рождения
        return f"Дата рождения: {self.birth_date}"

    def subscribe(self, user):
        #подписка на другого пользователя или сообщество
        print(f"{self.name} подписался на {user.name}")


class Community(User):
    def __init__(self, name, description):
        # Вызываем конструктор базового класса и сохраняем описание
        super().__init__(name)
        self.description = description

    def info(self):
        # Переопределяем метод для вывода описания сообщества
        return f"Описание: {self.description}"

# создаем объекты
p1 = Person("Иван", "10.05.1995")
p2 = Person("Мария", "22.08.2000")
group = Community("Python для всех", "Группа любителей программирования")

# вызываем методы
p1.describe()         # Напечатает имя и дату рождения
group.describe()      # Напечатает имя и описание

p1.subscribe(group)   # Человек подписывается на сообщество
p1.send_message(p2, "Привет!") # Отправка сообщения
group.post("Новый урок готов!") # Пост на стене сообщества