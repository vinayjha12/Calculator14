import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://pegasus-api-qa.inseego.com"

COMMON_HEADERS = {
    "x-tenant-name": "VVDN DeviceSQA",
    "Cache-Control": "no-cache",
    "Referer": "https://pegasusqaapimanagement.developer.azure-api.net/",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
}

# ==================== TEST FUNCTIONS ====================
def test_tc_001_get_device_config_template():
    """
    Test ID: TC_001
    Name: Get device config template with all valid headers
    Expected: 200 OK
    """
    url = f"{BASE_URL}/template/api/device-config-template/TemplateABC_1"
    headers = {
        "x-tenant-name": "VVDN DeviceSQA",
        "sec-ch-ua-platform": "\"Linux\"",
        "Cache-Control": "no-cache",
        "Referer": "https://pegasusqaapimanagement.developer.azure-api.net/",
        "x-application-name": "Inseego Connect",
        "x-ms-api-devportal": "templates",
        "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        "sec-ch-ua-mobile": "?0",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        "subscription-Key": "b3af1e95374e4093b28ed737b5c423f0"
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200