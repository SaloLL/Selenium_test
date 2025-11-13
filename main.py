from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


def goto_bugs_page(driver):
    try:
        # Abrir la página
        driver.get("https://qa-practice.netlify.app/bugs-form")
        # Crear el objeto de espera explícita (máx 10 segundos)
        wait = WebDriverWait(driver, 10)
        # Esperar hasta que el botón de registro sea visible
        wait.until(EC.visibility_of_element_located((By.ID, "registerBtn")))
    except TimeoutException:
        print("No se ha cargado la página en el tiempo esperado")
    except Exception as e:
        print(f'Error al abrir la página: {e}')

def fill_form(driver):
    try:
        # Buscamos el primer campo con el atributo name (#firstName con Rel CSS selector)
        input_field = driver.find_element(By.CSS_SELECTOR, "#firstName")
        # Llenamos el campo con el texto "Selenium"
        input_field.send_keys("Salomón")
        # Ahora continuamos con el segundo campo (#lastName)
        input_field = driver.find_element(By.CSS_SELECTOR, "#lastName")
        input_field.send_keys("Orozco")
        # Continuamos con el número de telefono (#phone)
        input_field = driver.find_element(By.CSS_SELECTOR, "#phone")
        input_field.send_keys("3002570086")
        # Seleccionamos la opcion de colombia en el dropdown
        Select(driver.find_element(By.ID, "countries_dropdown_menu")).select_by_value("Colombia")
        # Escribimos el correo (#emailAddress)
        input_field = driver.find_element(By.CSS_SELECTOR, "#emailAddress")
        input_field.send_keys("salomonorozcoj@gmail.com")
        # Escribimos una contraseña de al menos 8 caracteres (#password)
        input_field = driver.find_element(By.CSS_SELECTOR, "#password")
        input_field.send_keys("12345678")
        # Activamos a la fuerza bruta el checkbox que está deshabilitado
        driver.execute_script("document.getElementById('exampleCheck1').checked = true;")
        # Hacemos click en el botón de registro para finalizar el proceso (#registerBtn)
        driver.find_element(By.ID, "registerBtn").click()
        # Esperamos a que aparezca el formulario de confirmación de registro por ID (results-section)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located((By.ID, "results-section")))
    except TimeoutException:
        print("No se pudo confirmar el registro")
    except Exception as e:
        print(f'Error al llenar el formulario: {e}')
    else:
        print("Formulario llenado correctamente")


def main():
    try:
        # Crear una nueva instancia del navegador
        driver = webdriver.Chrome()
        goto_bugs_page(driver)
        fill_form(driver)
    except Exception as e:
        print(f'Error al ejecutar el script: {e}')
    else:
        print("Script ejecutado correctamente")
    finally:
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    main()
