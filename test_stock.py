import requests
import json
from bs4 import BeautifulSoup
from stock_checker import check_stock

url = "https://yostarkr.store/product/%EB%AA%85%EC%9D%BC%EB%B0%A9%EC%A3%BC-%EC%83%81%EA%B2%AC%ED%99%98-%EA%B8%B0%EB%85%90-%EC%BB%AC%EB%A0%89%EC%85%98-%EC%B9%B4%EB%93%9C-%EC%84%B8%ED%8A%B8/707/category/27/display/1/"


status = check_stock(url)

print("Stock status:", status)


unknown_url = "https://example.com"

status = check_stock(unknown_url)

print("Unknown site status:", status)

error_url = "https://invalid.example"

status = check_stock(error_url)

print("Error site status:", status)