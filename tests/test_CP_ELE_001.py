from playwright.sync_api import Page, expect

def test_cp_ELE_001_redireccion_logo_lacomet(page: Page) -> None:
    page.goto("http://lacomet-pruebas-local.local/")
    page.get_by_role("link", name="Acerca de").click()
    page.get_by_role("link", name="Nuestra Historia").click()
    page.get_by_role("link", name="LACOMET", exact=True).click()
    expect(page).to_have_url("http://lacomet-pruebas-local.local/")