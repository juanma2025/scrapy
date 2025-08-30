import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Carpeta de descarga
download_dir = os.path.join(os.getcwd(), 'datasets')
os.makedirs(download_dir, exist_ok=True)

# Configuración de Chrome para descargar automáticamente
options = webdriver.ChromeOptions()
prefs = {'download.default_directory': download_dir}
options.add_experimental_option('prefs', prefs)

driver = webdriver.Chrome(options=options)
driver.get('https://datos.gob.es/es/catalogo')

# Buscar un dataset
search_box = driver.find_element(By.NAME, 'search_api_fulltext')
search_box.send_keys('poblacion')
search_box.send_keys(Keys.RETURN)
time.sleep(3)

# Seleccionar el primer resultado y descargar
dataset_link = driver.find_element(By.CSS_SELECTOR, '.dataset-heading a')
dataset_link.click()
time.sleep(2)

# Buscar el enlace de descarga (puede variar según el dataset)
download_btn = driver.find_element(By.PARTIAL_LINK_TEXT, 'CSV')
download_btn.click()
time.sleep(5)  # Espera la descarga

driver.quit()
print(f'Descarga completada en: {download_dir}')