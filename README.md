# 📊 FastAPI Контрольная работа №3 - Отчёт о тестировании



## Установка и запуск
### 1. Создание виртуального окружения
```bash
python -m venv venv
venv\Scripts\activate
```
### 2. Установка зависимостей
```bash
pip install -r requirements.txt
```
### 3. Настройка окружения
Скопируйте файл .env.example в .env:
```bash
copy .env.example .env
```
### 4. Инициализация базы данных
```bash
python init_db.py
```
### 5. Запуск приложения
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Результаты тестирования

### 1. Регистрация нового пользователя

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/register" -Method POST -ContentType "application/json" -Body '{"username":"user1","password":"pass123"}'
```

**Результат:**

```
StatusCode        : 201
StatusDescription : Created
Content           : {"message":"New user created"}
```

![Регистрация пользователя](Scren-01.png)

---

### 2. GET логин с Basic Auth (Задание 6.2)

**Команда:**

```
$cred = "user1:pass123"
$encodedCred = [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes($cred))
Invoke-WebRequest -Uri "http://localhost:8000/login" -Headers @{Authorization = "Basic $encodedCred"}
```

**Результат:**

```
StatusCode        : 200
StatusDescription : OK
Content           : {"message":"Welcome, user1!"}
```

**  Скриншот:** `https://screenshots/2_get_login.png`

---

### 3. POST логин с получением JWT токена (Задание 6.4, 6.5)

**Команда:**

```
$response = Invoke-WebRequest -Uri "http://localhost:8000/login" -Method POST -ContentType "application/json" -Body '{"username":"user1","password":"pass123"}'
$token = ($response.Content | ConvertFrom-Json).access_token
Write-Host "Token: $token"
```

**Результат:**

```
Token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c2VyMSIsImV4cCI6MTc3NjA2MjgyOCwiaWF0IjoxNzc2MDYxMDI4fQ.k1pyZ1_WL-W6d8J8k1nohP4Th42QM79woCpxi_-CRwU
```

**  Скриншот:** `https://screenshots/3_post_login_jwt.png`

---

### 4️. Доступ к защищенному ресурсу (Задание 6.4)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/protected_resource" -Headers @{Authorization = "Bearer $token"}
```

**Результат:**

```
StatusCode        : 200
StatusDescription : OK
Content           : {"message":"Access granted"}
```

**  Скриншот:** `https://screenshots/4_protected_resource.png`

---

### 5️. Создание Todo (Задание 8.2)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/todos" -Method POST -ContentType "application/json" -Body '{"title":"Buy milk","description":"Get 2 liters"}'
```

**Результат:**

```
StatusCode        : 201
StatusDescription : Created
Content           : {"id":1,"title":"Buy milk","description":"Get 2 liters","completed":false}
```

**  Скриншот:** `https://screenshots/5_create_todo.png`

---

### 6️. Получение Todo по ID (Задание 8.2)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/todos/1"
```

**Результат:**

```
StatusCode        : 200
StatusDescription : OK
Content           : {"id":1,"title":"Buy milk","description":"Get 2 liters","completed":false}
```

**  Скриншот:** `https://screenshots/6_get_todo.png`

---

###


### 7️. Обновление Todo (Задание 8.2)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/todos/1" -Method PUT -ContentType "application/json" -Body '{"title":"Buy eggs","description":"Get 12 eggs","completed":true}'
```

**Результат:**

```
StatusCode        : 200
StatusDescription : OK
Content           : {"id":1,"title":"Buy eggs","description":"Get 12 eggs","completed":true}
```

**  Скриншот:** `https://screenshots/7_update_todo.png`

---

### 8️. Удаление Todo (Задание 8.2)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/todos/1" -Method DELETE
```

**Результат:**

```
StatusCode        : 200
StatusDescription : OK
Content           : {"message":"Todo deleted successfully"}
```

**  Скриншот:** `https://screenshots/8_delete_todo.png`

---

### 9️. Логин как Admin (Задание 7.1)

**Команда:**

```
$response = Invoke-WebRequest -Uri "http://localhost:8000/login" -Method POST -ContentType "application/json" -Body '{"username":"admin","password":"adminpass"}'
$adminToken = ($response.Content | ConvertFrom-Json).access_token
```

**  Скриншот:** `https://screenshots/9_admin_login.png`

---

### 10. Доступ к Admin ресурсу (Задание 7.1)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/admin/resource" -Headers @{Authorization = "Bearer $adminToken"}
```

**Результат:**

```
StatusCode        : 200
StatusDescription : OK
Content           : {"message":"Welcome admin admin! You have full access."}
```

**  Скриншот:** `https://screenshots/10_admin_resource.png`

---

### 1️1️. Регистрация в SQLite (Задание 8.1)

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/register-sqlite" -Method POST -ContentType "application/json" -Body '{"username":"bob","password":"bob123"}'
```

**Результат:**

```
StatusCode        : 201
StatusDescription : Created
Content           : {"message":"User registered successfully!"}
```

**  Скриншот:** `https://screenshots/11_sqlite_register.png`

---

##   Проверка обработки ошибок

### 1️2️. Неверный пароль (Basic Auth) - проверка ошибки 401

**Команда:**

```
$cred = "alice:wrongpass"
$encodedCred = [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes($cred))
Invoke-WebRequest -Uri "http://localhost:8000/login" -Headers @{Authorization = "Basic $encodedCred"}
```

**Результат:**

```
Invoke-WebRequest : {"detail":"Invalid credentials"}
```

**  Скриншот:** `https://screenshots/12_wrong_password.png`

---

### 1️3️. Несуществующий пользователь (JWT) - проверка ошибки 404

**Команда:**

```
Invoke-WebRequest -Uri "http://localhost:8000/login" -Method POST -ContentType "application/json" -Body '{"username":"nonexistent","password":"pass"}'
```

**Результат:**

```
Invoke-WebRequest : {"detail":"User not found"}
```

**  Скриншот:** `https://screenshots/13_user_not_found.png`

---

### 1️4️. Доступ без прав (user пытается зайти в admin/resource) - проверка ошибки 403

**Команда:**

```
$response = Invoke-WebRequest -Uri "http://localhost:8000/login" -Method POST -ContentType "application/json" -Body '{"username":"testuser","password":"testpass"}'
$userToken = ($response.Content | ConvertFrom-Json).access_token
Invoke-WebRequest -Uri "http://localhost:8000/admin/resource" -Headers @{Authorization = "Bearer $userToken"}
```

**Результат:**

```
Invoke-WebRequest : {"detail":"Access denied. Required roles: ['admin'], your role: user"}
```

**  Скриншот:** `https://screenshots/14_access_denied.png`

---

### 1️5️. Несуществующий Todo - проверка ошибки 404

**Команда:**

```
Invoke-WebRequest -Uri


"http://localhost:8000/todos/9999"
```

**Результат:**

```
Invoke-WebRequest : {"detail":"Todo not found"}
```

**  Скриншот:** `https://screenshots/15_todo_not_found.png`

---

## Таблица результатов

| № | Тест | Статус | Код ответа |
|---|------|--------|------------|
| 1 | Регистрация пользователя | **  PASS** | 201 |
| 2 | GET логин Basic Auth | **  PASS** | 200 |
| 3 | POST логин JWT | **  PASS** | 200 |
| 4 | Доступ к защищенному ресурсу | **  PASS** | 200 |
| 5 | Создание Todo | **  PASS** | 201 |
| 6 | Получение Todo | **  PASS** | 200 |
| 7 | Обновление Todo | **  PASS** | 200 |
| 8 | Удаление Todo | **  PASS** | 200 |
| 9 | Логин как Admin | **  PASS** | 200 |
| 10 | Доступ к Admin ресурсу | **  PASS** | 200 |
| 11 | Регистрация в SQLite | **  PASS** | 201 |
| 12 | Неверный пароль | **  PASS** | 401 |
| 13 | Несуществующий пользователь | **  PASS** | 404 |
| 14 | Доступ без прав | **  PASS** | 403 |
| 15 | Несуществующий Todo | **  PASS** | 404 |

## Выполненные задания

| Задание | Описание | Статус |
|---------|----------|--------|
| 6.2 | Basic аутентификация с хешированием паролей  
| 6.3 | Управление документацией (DEV/PROD режимы)  
| 6.4 | JWT аутентификация  
| 6.5 | Расширенная JWT + Rate Limiting  
| 7.1 | RBAC (роли admin/user/guest)  
| 8.1 | SQLite + регистрация пользователей  
| 8.2 | CRUD операции для Todo  
---

