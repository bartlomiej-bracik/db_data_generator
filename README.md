# Aplikacja Docker — db data generator

## 📋 Opis
Aplikacja służy do generowania tabel w bazie danych mySQL. Wygenerowane dane mogą posłużyć w celach testowych. Dostępne dane to nazwiska, adresy, email, numery telefonu i stanowiska.

![Rzut aplikacji webowej](web_page/image1.png)

Aplikacja składa się z trzech głównych komponentów uruchamianych za pomocą Dockera:

- **Frontend** — interfejs użytkownika aplikacji w React.
- **Backend** — API oraz logika biznesowa w Python.
- **Baza danych** — mySQL.

Całe środowisko może zostać uruchomione za pomocą `Docker Compose`, dzięki czemu nie ma potrzeby instalowania poszczególnych usług bezpośrednio na komputerze. Należy zainstalować Docera ze strony producenta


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

Edytuj plik `.env` na podstawie `.env.example`:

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

> Wartości zawarte w `.env` należy dostosować do konfiguracji konkretnego projektu. W przypadku zmiany użytkownika należy nadać mu uprawnienia insert,create,select 

## 🚀 Uruchomienie aplikacji

Uruchom wszystkie kontenery wpisując komende w katalogu projektu:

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

- Aplikacja webowa: `http://localhost:8010`
- Backend : `http://localhost:8000`
- Baza danych: dostępna wewnątrz sieci Docker pod nazwą `mysql` (zmapowana na `http://localhost:8000` )
- Jesli użytkownik chce skorzystać z własnej bazy danych może skonfigurować to w formularzu aplikacji webowej
Porty należy dostosować do wartości znajdujących się w `docker-compose.yml`.

## 🐳 Docker Compose

Przykładowa konfiguracja:

```yaml
services:
 app: 
   build: 
      context: . 
      dockerfile: dockerfileFolder/app/Dockerfile 
   container_name: python_app 
   ports:
     - "8000:8000" 
   env_file:
        - .env 
   volumes:
     - ./app:/app 
   depends_on: 
    mysql: 
      condition: service_healthy
 
 front-app:
   build:
     context: ./web_page
     dockerfile: Dockerfile
   container_name: Webpage
   ports:
      - "8010:80"

     
 mysql:
    image: mysql
    container_name: mysql_db
    restart: unless-stopped
    environment: 
      MYSQL_DATABASE: ${MYSQL_DATABASE}
      MYSQL_USER: ${MYSQL_USER}
      MYSQL_PASSWORD: ${MYSQL_PASSWORD} 
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
    ports:
       - "8090:3306"
    volumes:
       - mysql_data:/var/lib/mysql
    healthcheck:
      test:
        [
          "CMD",
          "mysqladmin",
          "ping",
          "-h",
          "localhost",
          "-u",
          "root",
          "-p${MYSQL_ROOT_PASSWORD}"
        ]
      interval: 5s
      timeout: 5s
      retries: 10


volumes: 
    mysql_data:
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
