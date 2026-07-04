"""Базовый HTTP-клиент с повторными запросами (Retry) и интеграцией с Allure."""

import json
from typing import Any, Dict, Optional
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry
import allure

from config import config

class BaseClient:
    """Обёртка над HTTP-клиентом для управления сессией, повторов и логирования в Allure."""

    def __init__(self, base_url: str = config.BASE_URL, timeout: int = config.REQUEST_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
        self._setup_retries()

    def _setup_retries(self) -> None:
        """Настройка повторных запросов при сбоях сервера."""
        retries = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[500, 502, 503, 504],
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def request(
        self,
        method: str,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Any] = None,
        cookies: Optional[Dict[str, str]] = None,
    ) -> requests.Response:
        """Выполняет HTTP-запрос, прикрепляет детали к отчёту Allure и возвращает requests.Response."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        step_name = f"HTTP {method.upper()} {url}"
        with allure.step(step_name):
            # Логирование запроса в Allure
            req_info = {
                "url": url,
                "method": method.upper(),
                "headers": headers or {},
                "params": params,
                "body": json_data,
                "cookies": cookies,
            }
            allure.attach(
                json.dumps(req_info, indent=2, ensure_ascii=False),
                name="Информация о запросе",
                attachment_type=allure.attachment_type.JSON,
            )

            response = self.session.request(
                method=method.upper(),
                url=url,
                headers=headers,
                params=params,
                json=json_data,
                cookies=cookies,
                timeout=self.timeout,
            )

            # Логирование ответа в Allure
            try:
                resp_text = json.dumps(response.json(), indent=2, ensure_ascii=False)
            except Exception:
                resp_text = response.text

            res_info = f"Статус-код: {response.status_code}\nТело ответа:\n{resp_text}"
            allure.attach(
                res_info,
                name=f"Ответ ({response.status_code})",
                attachment_type=allure.attachment_type.TEXT,
            )

            return response
