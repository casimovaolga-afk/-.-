from pages.landing_page import LandingPage

def test_go_to_catalog(driver):
    landing = LandingPage(driver)
    landing.open_url("https://excursium.com/")
    landing.go_to_catalog()
    assert "ekskursii-dlya-shkolnikov" in driver.current_url
