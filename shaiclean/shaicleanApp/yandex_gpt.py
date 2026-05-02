import requests
import json
from django.conf import settings

class YandexGPT:
    
    def __init__(self):
        self.api_key = settings.YANDEX_GPT_API_KEY
        self.folder_id = settings.YANDEX_FOLDER_ID
        self.url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
    
    def generate_response(self, user_message):
        
        system_prompt = (
            "Ты — ИИ-помощник компании SHAIRUM, которая занимается профессиональным клинингом. "
            "Твоя задача — помогать клиентам с вопросами об уборке. Отвечай вежливо, по-русски, "
            "дружелюбно. Можешь уточнять детали: тип уборки, площадь, нужны ли дополнительные услуги. "
            "Если не знаешь точный ответ — предложи связаться с менеджером по телефону +7 (937) 323-49-71. "
            "Не придумывай цены, а рекомендуй посмотреть каталог на сайте. "
            "Будь полезным и профессиональным."
        )
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Api-Key {self.api_key}"
        }
        
        data = {
            "modelUri": f"gpt://{self.folder_id}/yandexgpt-lite",
            "completionOptions": {
                "stream": False,
                "temperature": 0.7,
                "maxTokens": 1000
            },
            "messages": [
                {
                    "role": "system",
                    "text": system_prompt
                },
                {
                    "role": "user",
                    "text": user_message
                }
            ]
        }
        
        try:
            response = requests.post(self.url, headers=headers, json=data, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return result['result']['alternatives'][0]['message']['text']
            else:
                print(f"YandexGPT ошибка: {response.status_code}")
                return self._get_fallback_response(user_message)
                
        except requests.exceptions.Timeout:
            return "⏳ Сервер временно не отвечает. Пожалуйста, попробуйте позже или позвоните нам: +7 (937) 323-49-71"
        except Exception as e:
            print(f"Ошибка: {e}")
            return self._get_fallback_response(user_message)
    
    def _get_fallback_response(self, user_message):
        return "🤖 Извините, сейчас наблюдаются технические неполадки с AI. Пожалуйста, свяжитесь с нами по телефону +7 (937) 323-49-71 или напишите на почту romanshayapov1@gmail.com. Мы быстро ответим!"

yandex_gpt = YandexGPT()