# Лабораторная работа 6: Аутентификация и авторизация в FastAPI (JWT + OAuth2)

## Задание 1. Подготовительный этап: создание проекта и первый коммит

1. Создайте новую директорию для проекта, назовите её фамилия_инициалы_j (например, ivanov_ii_jwt) и перейдите в неё.
![alt text](images/image.png)

2. Инициализируйте git-репозиторий:
![alt text](images/image-1.png)

3. Создайте файл .gitignore и добавьте стандартные исключения для Pythonпроектов (шаблон: https://github.com/github/gitignore/blob/main/Python.gitignore).
![alt text](images/images/images/image-2.png)

4. Инициализируйте проект при помощи uv:
![alt text](images/image-3.png)

5. Создайте виртуальное окружение и установите необходимые пакеты:
![alt text](images/image1.png)
![alt text](images/image-15.png)
![alt text](images/image-4.png)

6. Создайте структуру директорий:
![alt text](images/image-5.png)

7. В app/config.py создайте базовый класс настроек (добавим параметры для JWT
и БД):
![alt text](images/image-6.png)

8. В app/database.py настройте асинхронное подключение к SQLite:
![alt text](images/image-7.png)

9. В app/main.py создайте минимальное приложение FastAPI с автогенерацией таблиц:
![alt text](images/image-8.png)

10. Запустите приложение и проверьте, что оно работает:
![alt text](images/image-9.png)
![alt text](images/image-10.png)

11. Сделайте первый коммит:
![alt text](images/image-11.png)

## Задание 2. Модель пользователя и CRUD (без хеширования)

1. Создайте файл app/models/user.py:
![alt text](images/image-12.png)

2. В app/models/\__init__.py добавьте:
![alt text](images/image-13.png)

3. Создайте Pydantic-схемы в app/schemas/user.py:
![alt text](images/image-14.png)

4. В app/schemas/\_\_init__.py:
![alt text](images/image-16.png)

5. Создайте роутер app/routers/users.py с базовыми CRUD-эндпоинтами (пароль пока храним в открытом виде):
![alt text](images/image-17.png)

6. В app/routers/\_\_init__.py экспортируйте роутер:
![alt text](images/image-18.png)

7. Подключите роутер в app/main.py.
![alt text](images/image-19.png)

8. Запустите приложение, через Swagger UI создайте пользователя (POST /users/) с email и паролем. Убедитесь, что пользователь создаётся.
![alt text](images/image-20.png)
![alt text](images/image-21.png)

9. Сделайте коммит:
![alt text](images/image-22.png)

## Задание 3. Хеширование паролей

1. В app/core/security.py создайте функции хеширования:
![alt text](images/image-23.png)

2. В роутере users.py импортируйте get_password_hash и замените прямое сохранение пароля на хеш:
![alt text](images/image-24.png)

3. Запустите приложение, создайте нового пользователя – в базе данных пароль должен храниться в захешированном виде.
![alt text](images/image-26.png)

4. Сделайте коммит:
![alt text](images/image-25.png)

## Задание 4. JWT: создание токенов и эндпоинт /token

1. В app/core/security.py добавьте функцию создания JWT:
![alt text](images/image-27.png)

2. Создайте схему токена в app/schemas/token.py:
![alt text](images/image-28.png)

3. Обновите app/schemas/\_\_init__.py:
![alt text](images/image-29.png)

4. Создайте роутер app/routers/auth.py для эндпоинта /token:
![alt text](images/image-30.png)

5. В app/routers/\_\_init__.py добавьте:
![alt text](images/image-31.png)

6. В app/main.py подключите auth_router:
![alt text](images/image-32.png)

7. Запустите приложение. Откройте /docs – появится кнопка "Authorize". Попробуйте выполнить POST /token с параметрами username (email) и password. Вы должны получить JSON с access_token.
![alt text](images/image-33.png)
![alt text](images/image-34.png)
![alt text](images/image-35.png)

8. Сделайте коммит:
![alt text](images/image-36.png)

## Задание 5. Защита маршрутов: зависимость get_current_user

1. В app/core/security.py добавьте функцию для получения текущего пользователя из токена (пока без проверки scopes):
![alt text](images/image-37.png)

2. Добавьте защищённый эндпоинт /users/me в app/routers/users.py:
![alt text](images/image-38.png)

3. Проверьте: откройте /docs, нажмите "Authorize", введите полученный ранее токен, затем вызовите GET /users/me. Должны получить данные текущего пользователя.
![alt text](images/image-39.png)

4. Сделайте коммит:
![alt text](images/image-40.png)

## Задание 6. OAuth2 Scopes: разграничение доступа

1. В модели User добавьте поле scopes (строка, например, "read:items write:items"):
![alt text](images/image-41.png)

2. При создании пользователя можно задавать scopes (пока оставим по умолчанию).
![alt text](images/image-42.png)

3. В app/schemas/token.py добавьте scopes в TokenData:
![alt text](images/image-43.png)

4. При создании токена включайте scopes пользователя:
![alt text](images/image-44.png)

5. Модифицируйте get_current_user для проверки scopes (используя SecurityScopes):
![alt text](images/image-45.png)

6. Создайте тестовый эндпоинт, требующий определённый scope (например, read:items). И добавьте в main.py подключение этого роутера
![alt text](images/image-46.png)
![alt text](images/image-47.png)

7. Проверьте: без токена – 401, с токеном, у которого нет scope read:items – 403.
![alt text](images/image-48.png)
![alt text](images/image-49.png)
![alt text](images/image-50.png)

8. Сделайте коммит:
![alt text](images/image-51.png)

## Задание 7. Самостоятельная работа (дополнительные коммиты)

1. Добавьте refresh token
    + Создайте таблицу refresh_tokens (связь с пользователем)
    ![alt text](images/image-52.png)
    + При логине выдавайте refresh_token (JWT с долгим сроком жизни).
    ![alt text](images/image-53.png)
    + Эндпоинт /refresh принимает refresh token, проверяет его и выдаёт новый access token.
    ![alt text](images/image-54.png)
    ![alt text](images/image-55.png)
    ![alt text](images/image-56.png)
    ![alt text](images/image-57.png)
    ![alt text](images/image-58.png)

2. Логирование действий
    + Подключите стандартную библиотеку logging или loguru.
    ![alt text](images/image-59.png)
    + Логируйте попытки входа, ошибки аутентификации, доступ к защищённым ресурсам.
    ![alt text](images/image-60.png)
    ![alt text](images/image-61.png)

3. Роли пользователей (админ, обычный пользователь)
    + Расширьте модель User полем role (admin/user).
    ![alt text](images/image-62.png)

    эндпоинт для админов
    ![alt text](images/image-65.png)

    + При создании токена добавляйте роль
    ![alt text](images/image-63.png)
    + Напишите зависимость require_role(role), проверяющую роль из токена.
    ![alt text](images/image-64.png)

    Создание user
    ![alt text](images/image-66.png)
    Проверка взаимодействия с эндпоинтом для admin
    ![alt text](images/image-67.png)

    admin
    ![alt text](images/image-68.png)
    ![alt text](images/image-69.png)

4. Тесты для аутентификации 
    + Установите pytest, pytest-asyncio, httpx.
    ![alt text](images/image-70.png)
    + Напишите тесты на регистрацию, логин, доступ к защищённому маршруту с валидным/невалидным токеном.
    ![alt text](images/image-71.png)
    ![alt text](images/image-72.png)
    ![alt text](images/image-73.png)

5. Документация в Swagger
    + Добавьте детальные описания для всех эндпоинтов (summary, description, примеры ответов).
    ![alt text](images/image-74.png)
    + Убедитесь, что scopes отображаются в документации
    ![alt text](images/image-75.png)
    ![alt text](images/image-76.png)
    ![alt text](images/image-77.png)