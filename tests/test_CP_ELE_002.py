from playwright.sync_api import Page, expect

def test_cp_ELE_002_navegacion_enlace_inicio(page: Page) -> None:
    page.goto("http://lacomet-pruebas-local.local/")
    page.get_by_role("link", name="Inicio").click()
    expect(page).to_have_url("http://lacomet-pruebas-local.local/")