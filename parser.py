from bs4 import BeautifulSoup
import re

def parse_cases():
    with open('vk_cases.html', 'r', encoding='utf-8') as file:
        html_content = file.read()
    
    soup = BeautifulSoup(html_content, 'html.parser')
    
    cases = []
    
    case_cards = soup.find_all('a', class_='case-card_wrapper__F9fy_')
    
    for card in case_cards:
        case_data = {}
        
        title_element = card.find('div', class_='case-card_title__sh4Oi')
        if title_element:
            case_data['title'] = title_element.get_text(strip=True)
        
        if card.get('href'):
            href = card['href']
            if href.startswith('/'):
                case_data['link'] = f'https://ads.vk.com{href}'
            else:
                case_data['link'] = href
        
        date_element = card.find('time', class_='case-card_text__EaGVe')
        if date_element:
            case_data['date'] = date_element.get_text(strip=True)
        
        description_element = card.find('div', class_='case-card_description__GGHR3')
        if description_element:
            case_data['description'] = description_element.get_text(strip=True)
        
        subtitle_element = card.find('div', class_='case-card_subtitle__pGFPM')
        if subtitle_element:
            case_data['company'] = subtitle_element.get_text(strip=True)
        
        cases.append(case_data)
    
    return cases

def main():
    result = parse_cases()
    
    print(f"Найдено кейсов: {len(result)}")
    print("=" * 50)
    
    for i, case in enumerate(result, 1):
        print(f"\n--- Кейс {i} ---")
        print(f"Название: {case.get('title', 'Не указано')}")
        print(f"Компания: {case.get('company', 'Не указано')}")
        print(f"Описание: {case.get('description', 'Не указано')}")
        print(f"Дата: {case.get('date', 'Не указана')}")
        print(f"Ссылка: {case.get('link', 'Не указана')}")

if __name__ == "__main__":
    main()