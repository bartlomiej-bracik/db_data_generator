# Aplikacja Docker — db generator

## 📋 Opis
Aplikacja służy do generowania tabel w bazie danych mySql. Wygenerowane dane mogą posłużyć w celach testowych. Dostepme dane to nazwiska, adresy, email, numery telefonu i stanowiska.

![Rzut aplikacji webowej](web_page/image.png)

Aplikacja składa się z trzech głównych komponentów uruchamianych za pomocą Dockera:

- **Frontend** — interfejs użytkownika aplikacji w React.
- **Backend** — API oraz logika biznesowa w Python.
- **Baza danych** — mySQL.

Całe środowisko może zostać uruchomione za pomocą `Docker Compose`, dzięki czemu nie ma potrzeby instalowania poszczególnych usług bezpośrednio na komputerze. Należy zainstalować Docera ze strony producenta



## 📁 Struktura projektu

Przykładowa struktura projektu:

```text
project/
├── frontend/
│   ├── Dockerfile
│   └── ...
├── backend/
│   ├── Dockerfile
│   └── ...
├── database/
│   └── ...
├── docker-compose.yml
├── .env
├── .env.example
└── README.md
```

## ⚙️ Wymagania

Przed uruchomieniem projektu należy zainstalować:

- Docker
- Docker Compose

Sprawdzenie instalacji:

```bash
docker --version
docker compose version
```

## 🔧 Konfiguracja

Utwórz plik `.env` na podstawie `.env.example`:

```bash
cp .env.example .env
```

Przykładowa konfiguracja:

```env
 MYSQL_DATABASE=my_database
 MYSQL_USER =app
 MYSQL_PASSWORD=haslo123 
 MYSQL_ROOT_PASSWORD= root_password


```

> Wartości zawarte w `.env` należy dostosować do konfiguracji konkretnego projektu.

## 🚀 Uruchomienie aplikacji

Uruchom wszystkie kontenery:

```bash
docker compose up -d --build
```

Sprawdź status kontenerów:

```bash
docker compose ps
```

Wyświetl logi:

```bash
docker compose logs -f
```

Logi konkretnego serwisu:

```bash
docker compose logs -f frontend
docker compose logs -f backend
docker compose logs -f db
```

## 🌐 Dostęp do aplikacji

Po uruchomieniu kontenerów:

- Aplikacja webowa: `http://localhost:3000`
- Baza danych: dostępna wewnątrz sieci Docker pod nazwą `mysql`
- Jesli użytkownik chce skorzystać z własnej bazy danych może skonfigurować to w formularzu aplikacji webowej
Porty należy dostosować do wartości znajdujących się w `docker-compose.yml`.

## 🐳 Docker Compose

Przykładowa konfiguracja:

```yaml
services:
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      DB_HOST: db
      DB_PORT: 5432
      DB_NAME: app
      DB_USER: app
      DB_PASSWORD: change_me
    depends_on:
      - db

  db:
    image: postgres:16
    environment:
      POSTGRES_DB: app
      POSTGRES_USER: app
      POSTGRES_PASSWORD: change_me
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## 🛑 Zatrzymanie aplikacji

Aby zatrzymać kontenery:

```bash
docker compose down
```

Aby zatrzymać kontenery i usunąć również wolumeny z danymi:

```bash
docker compose down -v
```

> `docker compose down -v` usuwa dane zapisane w wolumenach. Używaj tej komendy ostrożnie.

## 🔄 Ponowne zbudowanie aplikacji

Po zmianach w `Dockerfile` lub zależnościach:

```bash
docker compose down
docker compose up -d --build
```

Można również wymusić ponowne zbudowanie obrazów:

```bash
docker compose build --no-cache
docker compose up -d
```

## 🗄️ Baza danych

Dane bazy są przechowywane w wolumenie Docker:

```text
mysql_data
```

Dzięki temu usunięcie samych kontenerów nie powoduje utraty danych.

Lista wolumenów:

```bash
docker volume ls
```

## 🔍 Debugowanie

Sprawdzenie logów:

```bash
docker compose logs -f backend
```

Wejście do kontenera:

```bash
docker compose exec backend sh
```

Sprawdzenie komunikacji między kontenerami:

```bash
docker compose exec backend ping db
```

Lista działających kontenerów:

```bash
docker ps
```

Jeżeli aplikacja nie uruchamia się poprawnie, warto sprawdzić:

1. Czy wszystkie kontenery są uruchomione.
2. Czy porty nie są zajęte przez inne aplikacje.
3. Czy zmienne środowiskowe w `.env` są poprawne.
4. Czy backend może połączyć się z bazą danych.
5. Logi poszczególnych kontenerów.

## 🧹 Czyszczenie środowiska

Usunięcie kontenerów:

```bash
docker compose down
```

Usunięcie kontenerów, sieci i wolumenów:

```bash
docker compose down -v
```

Usunięcie nieużywanych obrazów, kontenerów i cache:

```bash
docker system prune
```

## 🔐 Bezpieczeństwo

Nie należy commitować do repozytorium rzeczywistych danych uwierzytelniających.

Plik `.env` powinien znajdować się w `.gitignore`:

```gitignore
.env
```

W repozytorium należy przechowywać jedynie przykładową konfigurację:

```text
.env.example
```

## 👨‍💻 Development

Uruchomienie środowiska developerskiego:

```bash
docker compose up --build
```

Podczas pracy nad projektem logi można obserwować za pomocą:

```bash
docker compose logs -f
```

Po zakończeniu pracy:

```bash
docker compose down
```
