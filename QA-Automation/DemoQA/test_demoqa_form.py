from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import time

UPLOAD_FILE = Path(__file__).parent / "test-data" / "upload.txt"


def run():
    if not UPLOAD_FILE.is_file():
        raise FileNotFoundError(f"No se encontró el archivo de prueba: {UPLOAD_FILE}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        try:
            page = browser.new_page()
            page.goto("https://demoqa.com/automation-practice-form")
            print(page.title())

            page.fill("#firstName", "Test")
            page.fill("#lastName", "User")
            page.fill("#userEmail", "test.user@example.com")
            page.click("#gender-radio-1")
            page.fill("#userNumber", "1234567890")
            page.locator("#dateOfBirthInput").fill("10 May 1990")

            page.locator("#subjectsInput").fill("computer science")
            page.locator("#subjectsInput").press("Enter")
            page.wait_for_timeout(500)

            page.locator("#hobbies-checkbox-1").click()
            page.locator("#hobbies-checkbox-2").click()
            page.locator("#hobbies-checkbox-3").click()
            page.set_input_files("#uploadPicture", str(UPLOAD_FILE))
            page.locator("#currentAddress").fill("123 Test Street")

            page.locator("#state").click()
            state_elements = page.locator("div[id^='react-select-3-option-']")
            num_states = state_elements.count()
            page.keyboard.press("Escape")

            for i in range(num_states):
                page.locator("#state").click()
                state_option = page.locator(f"#react-select-3-option-{i}")
                state_name = state_option.inner_text()
                state_option.click()
                print(f"\\n--- Estado seleccionado: {state_name} ---")
                expect(page.locator("#state")).to_contain_text(state_name)

                page.locator("#city").click()
                city_elements = page.locator("div[id^='react-select-4-option-']")
                num_cities = city_elements.count()

                if num_cities > 0:
                    page.keyboard.press("Escape")
                    for j in range(num_cities):
                        page.locator("#city").click()
                        city_option = page.locator(f"#react-select-4-option-{j}")
                        city_name = city_option.inner_text()
                        city_option.click()
                        print(f"  -> Ciudad seleccionada: {city_name}")
                        expect(page.locator("#city")).to_contain_text(city_name)
                else:
                    print("  -> Este estado no tiene ciudades desplegables.")
                    page.keyboard.press("Escape")

            page.locator("#submit").click()
            modal_content = page.locator(".modal-content")
            fila_nombre = page.locator("tr").filter(has_text="Student Name")

            expect(fila_nombre).to_contain_text("Test User")
            expect(modal_content).to_be_visible()
            expect(modal_content).to_contain_text("Test User")
            expect(modal_content).to_contain_text("Computer Science")
            expect(modal_content).to_contain_text("Rajasthan")

            print("El formulario se ha enviado y se muestra el modal de confirmación.")
            input("Presioná Enter para cerrar el navegador...")
        finally:
            browser.close()


if __name__ == "__main__":
    run()
