from src.vacancies import Vacancy
from src.api_hh  import HeadHunterAPI  # твой класс для работы с API

def user_menu():
    print("\nДобро пожаловать! Выберите опцию:")
    print("1. Поиск вакансий по ключевому слову")
    print("2. Получить топ N вакансий по зарплате")
    print("3. Найти вакансии с ключевым словом в описании")
    print("4. Выйти")

def get_integer_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Пожалуйста, введите положительное число.")
                continue
            return value
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите число.")

def _connect():
    """Возвращает объект API для работы с вакансиями"""
    return HeadHunterAPI()

def main():
    api = _connect()

    while True:
        user_menu()
        choice = input("Введите номер опции: ").strip()

        if choice == '1':
            keyword = input("Введите поисковый запрос для поиска вакансий: ").strip()
            try:
                vacancies = api.get_vacancies(keyword)
                if not vacancies:
                    print("Вакансии не найдены.")
                else:
                    for vac in vacancies:
                        vacancy_obj = Vacancy(
                            title=vac.get('name', 'Нет названия'),
                            url=vac.get('alternate_url', 'Нет ссылки'),
                            salary=vac.get('salary'),
                            description=vac.get('snippet', {}).get('requirement', ''),
                            experience=vac.get('experience', {}).get('name', 'Не указано')
                        )
                        print(vacancy_obj)
            except Exception as e:
                print(f"Произошла ошибка: {e}")

        elif choice == '2':
            N = get_integer_input("Введите количество топ вакансий по зарплате: ")
            keyword = input("Введите поисковый запрос (или оставьте пустым): ").strip()
            try:
                vacancies = api.get_vacancies(keyword)
                vacancy_objects = [
                    Vacancy(
                        title=vac.get('name', 'Нет названия'),
                        url=vac.get('alternate_url', 'Нет ссылки'),
                        salary=vac.get('salary'),
                        description=vac.get('snippet', {}).get('requirement', ''),
                        experience=vac.get('experience', {}).get('name', 'Не указано')
                    )
                    for vac in vacancies
                ]
                top_vacancies = sorted(vacancy_objects, reverse=True)[:N]
                for vac in top_vacancies:
                    print(vac)
            except Exception as e:
                print(f"Произошла ошибка: {e}")

        elif choice == '3':
            keyword_in_desc = input("Введите ключевое слово для поиска в описании вакансии: ").strip().lower()
            try:
                vacancies = api.get_vacancies("")
                found = [
                    Vacancy(
                        title=vac.get('name', 'Нет названия'),
                        url=vac.get('alternate_url', 'Нет ссылки'),
                        salary=vac.get('salary'),
                        description=vac.get('snippet', {}).get('requirement', ''),
                        experience=vac.get('experience', {}).get('name', 'Не указано')
                    )
                    for vac in vacancies
                    if keyword_in_desc in (vac.get('snippet', {}).get('requirement', '') or '').lower()
                ]
                if not found:
                    print("Вакансии с указанным ключевым словом не найдены.")
                else:
                    for vac in found:
                        print(vac)
            except Exception as e:
                print(f"Произошла ошибка: {e}")

        elif choice == '4':
            print("Выход из программы.")
            break
        else:
            print("Некорректный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()