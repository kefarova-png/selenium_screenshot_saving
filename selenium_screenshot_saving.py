#  Импортируем необходимые библиотеки и модули
import datetime
import time
from trio import current_time
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


#  Chrome. Создаём переменную для опций браузера
options = webdriver.ChromeOptions()
#  Пишем в опции: detach, True -- чтобы Chrome не закрывал окно браузера после завершения работы кода
options.add_experimental_option("detach",True)
#  Создаём вебдрайвер Chrome, с автоматической проверкой/установкой драйвера и c настройками, которые в options
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)
#  Открываем вебдрайвером ссылку
driver.get('https://saucedemo.com/')
#  Устанавливаем размер окна
driver.set_window_size(1920,1080)

#  Нажмём кнопку ENTER на клавиатуре при активном поле ввода пароля
driver.find_element(By.XPATH, "//input[@id='password']").send_keys(Keys.ENTER)
print('ENTER pressed')

#  Сделаем скриншот, сохраним в заданную папку
now_date = datetime.datetime.now().strftime("%Y.%m.%d-%H.%M.%S")
screenshot_name = 'ScreenShot_' + now_date + '.png'
driver.save_screenshot('X:\\PycharmProjects\\ALEKSANDR_BOGOMOLOV\\selenium_screenshot_saving\\Screenshots\\' + screenshot_name)
print(screenshot_name)

#  Закрываем браузер
driver.close()