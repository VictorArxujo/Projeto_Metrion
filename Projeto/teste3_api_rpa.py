import requests
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# --- CONFIGURAÇÃO ---
# SUBSTITUA PELA SUA CHAVE DA WEATHERAPI
API_KEY = 'SUA_API_KEY_AQUI' 
BASE_URL = "http://api.weatherapi.com/v1/current.json"
FORM_URL = "https://forms.gle/pp5zSMEvmHisxjcn8"

CIDADES = [
    'Londrina, PR',
    'São Paulo, SP',
    'Porto Alegre, RS',
    'Florianópolis, SC'
]

def get_weather_data(city):
    """Busca dados climáticos da API."""
    try:
        params = {'key': API_KEY, 'q': city, 'aqi': 'no'}
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        return {
            'cidade': city,
            'localtime': data['location']['localtime'],
            'temp_c': data['current']['temp_c'],
            'humidity': data['current']['humidity'],
            'pressure_mb': data['current']['pressure_mb']
        }
    except Exception as e:
        print(f"Erro ao buscar dados para {city}: {e}")
        return None

def submit_form(driver, data):
    """Preenche e envia o formulário do Google."""
    try:
        driver.get(FORM_URL)
        wait = WebDriverWait(driver, 10)
        
        # Seletores (XPaths baseados na ordem dos inputs de texto)
        # Cidade
        input_cidade = wait.until(EC.visibility_of_element_located((By.XPATH, "(//input[@type='text'])[1]")))
        input_cidade.send_keys(str(data['cidade']))
        
        # Data e Hora
        input_data = driver.find_element(By.XPATH, "(//input[@type='text'])[2]")
        input_data.send_keys(str(data['localtime']))
        
        # Temperatura
        input_temp = driver.find_element(By.XPATH, "(//input[@type='text'])[3]")
        input_temp.send_keys(str(data['temp_c']))
        
        # Umidade
        input_umidade = driver.find_element(By.XPATH, "(//input[@type='text'])[4]")
        input_umidade.send_keys(str(data['humidity']))
        
        # Pressão
        input_pressao = driver.find_element(By.XPATH, "(//input[@type='text'])[5]")
        input_pressao.send_keys(str(data['pressure_mb']))
        
        # Botão Enviar
        btn_enviar = driver.find_element(By.XPATH, "//div[@role='button'][.//span[text()='Enviar']]")
        btn_enviar.click()
        
        # Aguarda confirmação (opcional, mas bom para garantir envio)
        time.sleep(2)
        print(f"Formulário enviado para {data['cidade']}!")
        
    except Exception as e:
        print(f"Erro ao enviar formulário para {data['cidade']}: {e}")

def main():
    if API_KEY == 'SUA_API_KEY_AQUI':
        print("ATENÇÃO: Você precisa inserir sua API Key da WeatherAPI na variável API_KEY no início do script.")
        return

    print("Iniciando coleta e automação...")
    
    # Configura WebDriver
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Descomente para rodar em background
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        for cidade in CIDADES:
            print(f"Processando {cidade}...")
            weather_data = get_weather_data(cidade)
            
            if weather_data:
                submit_form(driver, weather_data)
            
            time.sleep(1) # Pequena pausa entre envios
            
    finally:
        driver.quit()
        print("Finalizado.")

if __name__ == "__main__":
    main()
