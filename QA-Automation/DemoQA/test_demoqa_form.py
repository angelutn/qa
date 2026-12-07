
from playwright.sync_api import sync_playwright, expect
import time

def run():

    with sync_playwright() as p:   
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        page.goto("https://demoqa.com/automation-practice-form")    
        print(page.title())
        page.fill("#firstName", "Test")
        page.fill("#lastName", "User")
        page.fill("#userEmail", "test.user@example.com")    
        page.click("#gender-radio-1")
        time.sleep(1)
        page.click("#gender-radio-2")
        time.sleep(1)
        page.click("#gender-radio-3")
        time.sleep(1)
        page.fill("#userNumber", "1234567890")
       
        page.locator("#dateOfBirthInput").fill("10 May 1990")
        
        page.locator("#subjectsInput").fill("computer science")
        page.locator("#subjectsInput").press("Enter")
        page.wait_for_timeout(1000)
        # page.keyboard.press("Enter")
        page.locator("#hobbies-checkbox-1").click()
        page.locator("#hobbies-checkbox-2").click()
        page.locator("#hobbies-checkbox-3").click() 
        page.set_input_files("#uploadPicture", "C:\\Users\\angel\\Documents\\para prueba.txt")
        page.locator("#currentAddress").fill("123 Test Street")
        # page.locator("#state").click()
        # page.locator("#react-select-3-option-0").click()
        
        page.locator("#state").click()
        time.sleep(1)
        state_elements = page.locator("div[id^='react-select-3-option-']")
        num_states = state_elements.count()
        
        page.keyboard.press("Escape")


        for i in range(num_states):
            page.locator("#state").click()
            time.sleep(1)
            
            state_option = page.locator(f"#react-select-3-option-{i}")
            state_name = state_option.inner_text()
            state_option.click()
            print(f"\n--- Estado seleccionado: {state_name} ---")
            time.sleep(2)
            expect(page.locator("#state")).to_contain_text(state_name)
            # 2. Abrir el combo de Ciudad para ver qué ciudades le corresponden a este estado
            page.locator("#city").click()
            time.sleep(1)
            
            city_elements = page.locator("div[id^='react-select-4-option-']")
            num_cities = city_elements.count()
            
            # Si tiene ciudades disponibles, las recorremos de forma automática
            if num_cities > 0:
                # Cerramos temporalmente el combo de ciudad para iterar limpio o seleccionamos sobre la marcha
                page.keyboard.press("Escape")
                
                for j in range(num_cities):
                    page.locator("#city").click()
                    time.sleep(1)
                    
                    city_option = page.locator(f"#react-select-4-option-{j}")
                    city_name = city_option.inner_text()
                    city_option.click()
                    print(f"  -> Ciudad seleccionada: {city_name}")
                    expect(page.locator("#city")).to_contain_text(city_name)
                    time.sleep(2)
            else:
                print("  -> Este estado no tiene ciudades desplegables.")
                page.keyboard.press("Escape")

        page.locator("#submit").click()
        time.sleep(2)

        modal_content = page.locator(".modal-content")
        fila_nombre = page.locator("tr").filter(has_text="Student Name")

        expect(fila_nombre).to_contain_text("Test User")
        expect(modal_content).to_be_visible()
        expect(modal_content).to_contain_text("Test User")
        expect(modal_content).to_contain_text("Computer Science")
        expect(modal_content).to_contain_text("Rajasthan")

        print("El formulario se ha enviado correctamente y se muestra el modal de confirmación.")
        
        input("Press Enter to exit...") 
        browser.close()
run()     


        


