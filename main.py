import os
import time
import requests


PROXY_URL = "http://127.0.0.1:10808"
API_URL = "http://ip-api.com/json/"


def ip_info(proxy_url: str | None = None) -> dict:
    proxies = {"http": proxy_url, "https": proxy_url} if proxy_url else None
    response = requests.get(API_URL, proxies=proxies, timeout=5)
    response.raise_for_status()
    return response.json()


def diagnostic():
    direct = ip_info()
    print(f"Прямое  | ip: {direct['query']} | страна: {direct['country']} | провайдер: {direct['isp']}")

    start = time.perf_counter()
    proxied = ip_info(PROXY_URL)
    elapsed = int((time.perf_counter() - start) * 1000)

    print(f"Прокси  | ip: {proxied['query']} | страна: {proxied['country']} | провайдер: {proxied['isp']} | {elapsed} мс")

    if direct["query"] != proxied["query"]:
        print("трафик идёт через туннель")
    else:
        print("ip совпадает , прокси не перехватывает трафик")


if __name__ == "__main__":
    diagnostic()