class Vacancy:
    """Класс для работы с вакансиями"""

    def __init__(self, title: str, url: str, salary: str | int, description: str, experience: str):
        self.title = title
        self.url = url
        self.salary = self._validate_salary(salary)
        self.description = description
        self.experience = experience

    def _validate_salary(self, salary) -> int:
        if salary in (None, "", "Зарплата не указана"):
            return 0

        # Если зарплата пришла как словарь из API
        if isinstance(salary, dict):
            salary_from = salary.get("from")
            salary_to = salary.get("to")

            # Приоритетно берем "from", иначе "to"
            if isinstance(salary_from, (int, float)):
                return int(salary_from)
            if isinstance(salary_to, (int, float)):
                return int(salary_to)
            return 0

        if isinstance(salary, str):
            salary = salary.replace(" ", "").replace("₽", "")
            if salary.isdigit():
                return int(salary)
            raise ValueError("Некорректный формат зарплаты")

        if isinstance(salary, (int, float)) and salary >= 0:
            return int(salary)

        raise ValueError("Зарплата должна быть положительным числом, словарём или None")

    def __eq__(self, other):
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary == other.salary

    def __lt__(self, other):
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary < other.salary

    def __repr__(self):
        return f"Vacancy(title={self.title!r}, salary={self.salary!r})"

    def __str__(self):
        return f"{self.title} — {self.salary} ({self.url})"