# mistal

Пример минимального chat completion с помощью официального Mistral Python SDK.

## Установка

```bash
pip install mistralai
```

## Получение API ключа

1. Зайдите в [Mistral Studio](https://console.mistral.ai).
2. Перейдите в раздел **API Keys**.
3. Нажмите **Create new key** и скопируйте ключ.

## Настройка переменной окружения

```bash
export MISTRAL_API_KEY="your_api_key_here"
```

## Запуск

Из корня проекта:

```bash
python main.py
```

## Документация

- https://docs.mistral.ai/inference/conversations/chat-completion
