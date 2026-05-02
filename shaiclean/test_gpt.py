import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shaiclean.settings')
django.setup()

from django.conf import settings
import requests
import json

def test_yandex_gpt():
    print("=" * 50)
    print("Тестирование YandexGPT")
    print("=" * 50)
    
    print(f"\nFolder ID: {settings.YANDEX_FOLDER_ID}")
    print(f"API Key: {settings.YANDEX_GPT_API_KEY[:15]}..." if settings.YANDEX_GPT_API_KEY else "API Key не задан!")
    
    headers = {
        "Authorization": f"Api-Key {settings.YANDEX_GPT_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "modelUri": f"gpt://{settings.YANDEX_FOLDER_ID}/yandexgpt-lite",
        "completionOptions": {
            "stream": False,
            "temperature": 0.6,
            "maxTokens": 200
        },
        "messages": [
            {
                "role": "system",
                "text": "Ты помощник. Отвечай кратко."
            },
            {
                "role": "user", 
                "text": "Привет!"
            }
        ]
    }
    
    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
    
    print(f"\nURL: {url}")
    print(f"Headers: {headers}")
    print(f"Data: {json.dumps(data, indent=2, ensure_ascii=False)}")
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        
        print(f"\nСтатус: {response.status_code}")
        print(f"Ответ: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            answer = result['result']['alternatives'][0]['message']['text']
            print(f"\n✅ AI ответил: {answer}")
        else:
            print(f"\n❌ Ошибка! Код: {response.status_code}")
            
            if response.status_code == 400:
                print("  → Неверный формат запроса. Проверьте:")
                print("     1. Правильно ли указан modelUri?")
                print("     2. Правильный ли Folder ID?")
                print("     3. Активирован ли YandexGPT в каталоге?")
            elif response.status_code == 401:
                print("  → Неверный API-ключ. Создайте новый в Yandex Cloud")
            elif response.status_code == 403:
                print("  → Нет доступа к каталогу. Проверьте Folder ID и права")
            elif response.status_code == 429:
                print("  → Превышен лимит запросов")
                
    except Exception as e:
        print(f"\n❌ Исключение: {e}")

if __name__ == "__main__":
    test_yandex_gpt()