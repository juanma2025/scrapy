from scrapy_selenium import SeleniumRequest
import scrapy

class CovidCountriesSpider(scrapy.Spider):
    name = "covid_countries"

    def start_requests(self):
        yield SeleniumRequest(
            url='https://www.worldometers.info/coronavirus/',
            callback=self.parse
        )

    def parse(self, response):
        rows = response.xpath('//table[contains(@id, "main_table")]/tbody[1]/tr')
        for row in rows:
            country = row.xpath('td[2]//text()').get()
            if country and country.strip():
                yield {
                    'country': country.strip(),
                    'total_cases': row.xpath('td[3]//text()').get(),
                    'total_deaths': row.xpath('td[5]//text()').get(),
                    'total_recovered': row.xpath('td[7]//text()').get(),
                } 