#!/bin/bash

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${GREEN}>>> Запуск системы очистки и деплоя...${NC}"

# 1. Проверка прав
if [ "$EUID" -ne 0 ]; then 
  echo -e "${RED}❌ Запусти через sudo!${NC}"
  exit 1
fi

# 2. ЗАПУСК ДЕМОНА (на случай, если он спит)
echo -e "${YELLOW}>>> Проверка Docker Daemon...${NC}"
service docker start

# 3. FORCE CLEANUP (Удаляем конфликты имен)
echo -e "${YELLOW}>>> Очистка конфликтующих контейнеров...${NC}"
# Удаляем контейнер, если он существует, чтобы избежать ошибки Conflict
docker rm -f fitness_bot_v2 > /dev/null 2>&1

# 4. ОБНОВЛЕНИЕ ПАКЕТОВ (Official Docker Repo)
echo -e "${YELLOW}>>> Проверка обновлений Docker...${NC}"
apt-get update -y && apt-get install -y docker-compose-plugin

# 5. ЗАПУСК
echo -e "${GREEN}>>> Собираем и запускаем чистую версию...${NC}"
docker compose up --build -d

echo -e "${GREEN}✅ ГОТОВО! Бот пересоздан и запущен.${NC}"
docker compose ps