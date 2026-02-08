# TODO Написать 3 класса с документацией и аннотацией типов
class Book:
    """
    Класс, описывающий книгу.
    Attributes:
        title (str): Название книги
        author (str): Автор книги
        pages (int): Количество страниц
    """
    def __init__(self, title: str, author: str, pages: int):
        """
        Инициализирует объект книги.
        Args:
            title (str): Название книги
            author (str): Автор книги
            pages (int): Количество страниц (должно быть положительным)
        Raises:
            ValueError: Если количество страниц меньше или равно 0
        Examples:
            >>> book = Book("Война и мир", "Лев Толстой", 1225)
            >>> book.title
            'Война и мир'
            >>> book.author
            'Лев Толстой'
        """
        self.title = title
        self.author = author
        # Валидация количества страниц
        if pages <= 0:
            raise ValueError("Количество страниц должно быть положительным числом")
        self.pages = pages
    def read_page(self, page_number: int) -> str:
        """
        Возвращает текст с указанной страницы.
        Args:
            page_number (int): Номер страницы для чтения
        Returns:
            str: Текст страницы
        Raises:
            ValueError: Если номер страницы вне диапазона
        Examples:
            >>> book = Book("Маленький принц", "Антуан де Сент-Экзюпери", 100)
            >>> result = book.read_page(50)
            >>> isinstance(result, str)
            True
        """
        ...
    def get_book_info(self) -> dict:
        """
        Возвращает информацию о книге в виде словаря.
        Returns:
            dict: Словарь с информацией о книге
        Examples:
            >>> book = Book("1984", "Джордж Оруэлл", 328)
            >>> info = book.get_book_info()
            >>> "title" in info
            True
        """
        ...
    def calculate_reading_time(self, words_per_minute: int) -> float:
        """
        Рассчитывает приблизительное время чтения книги.
        Args:
            words_per_minute (int): Скорость чтения в словах в минуту
        Returns:
            float: Время чтения в часах
        Raises:
            ValueError: Если скорость чтения не положительная
        Examples:
            >>> book = Book("Гарри Поттер", "Дж. К. Роулинг", 400)
            >>> time = book.calculate_reading_time(250)
            >>> time > 0
            True
        """
        ...
class Smartphone:
    """
    Класс, описывающий смартфон.
    Attributes:
        brand (str): Бренд смартфона
        model (str): Модель смартфона
        battery_level (int): Уровень заряда батареи в процентах (0-100)
    """
    def __init__(self, brand: str, model: str, battery_level: int):
        """
        Инициализирует объект смартфона.
        Args:
            brand (str): Бренд смартфона
            model (str): Модель смартфона
            battery_level (int): Уровень заряда батареи (0-100%)
        Raises:
            ValueError: Если уровень заряда вне диапазона 0-100
        Examples:
            >>> phone = Smartphone("Apple", "iPhone 14", 85)
            >>> phone.brand
            'Apple'
            >>> phone.battery_level
            85
        """
        self.brand = brand
        self.model = model
        # Валидация уровня заряда
        if not 0 <= battery_level <= 100:
            raise ValueError("Уровень заряда должен быть в диапазоне от 0 до 100")
        self.battery_level = battery_level
    def make_call(self, phone_number: str, duration_minutes: int) -> bool:
        """
        Совершает телефонный звонок.
        Args:
            phone_number (str): Номер телефона для звонка
            duration_minutes (int): Длительность звонка в минутах
        Returns:
            bool: True если звонок успешно совершен, False в противном случае
        Raises:
            ValueError: Если номер телефона пустой или длительность отрицательная
        Examples:
            >>> phone = Smartphone("Samsung", "Galaxy S23", 50)
            >>> phone.make_call("+79991234567", 5)
            True
        """
        ...
    def charge(self, percentage: int) -> int:
        """
        Заряжает смартфон на указанный процент.
        Args:
            percentage (int): Процент для зарядки
        Returns:
            int: Новый уровень заряда
        Raises:
            ValueError: Если процент зарядки отрицательный
        Examples:
            >>> phone = Smartphone("Xiaomi", "Redmi Note 11", 30)
            >>> new_level = phone.charge(20)
            >>> 30 <= new_level <= 50
            True
        """
        ...
    def install_app(self, app_name: str, storage_required_mb: int) -> bool:
        """
        Устанавливает приложение на смартфон.
        Args:
            app_name (str): Название приложения
            storage_required_mb (int): Требуемое место в мегабайтах
        Returns:
            bool: True если установка успешна, False в противном случае
        Raises:
            ValueError: Если название пустое или место отрицательное
        Examples:
            >>> phone = Smartphone("Google", "Pixel 7", 75)
            >>> phone.install_app("Telegram", 100)
            True
        """
        ...
class CoffeeMachine:
    """
    Класс, описывающий кофемашину.
    Attributes:
        brand (str): Бренд кофемашины
        water_level_ml (int): Уровень воды в миллилитрах
        coffee_beans_g (int): Количество кофейных зерен в граммах
    """
    def __init__(self, brand: str, water_level_ml: int, coffee_beans_g: int):
        """
        Инициализирует объект кофемашины.
        Args:
            brand (str): Бренд кофемашины
            water_level_ml (int): Уровень воды в миллилитрах
            coffee_beans_g (int): Количество кофейных зерен в граммах
        Raises:
            ValueError: Если уровни воды или зерен отрицательные
        Examples:
            >>> machine = CoffeeMachine("DeLonghi", 1000, 500)
            >>> machine.brand
            'DeLonghi'
            >>> machine.water_level_ml
            1000
        """
        self.brand = brand
        # Валидация уровней воды и зерен
        if water_level_ml < 0:
            raise ValueError("Уровень воды не может быть отрицательным")
        self.water_level_ml = water_level_ml
        if coffee_beans_g < 0:
            raise ValueError("Количество кофейных зерен не может быть отрицательным")
        self.coffee_beans_g = coffee_beans_g
    def make_coffee(self, coffee_type: str, cup_size_ml: int) -> bool:
        """
        Готовит кофе выбранного типа.
        Args:
            coffee_type (str): Тип кофе (espresso, cappuccino, latte)
            cup_size_ml (int): Размер чашки в миллилитрах
        Returns:
            bool: True если кофе успешно приготовлен, False в противном случае
        Raises:
            ValueError: Если тип кофе не поддерживается или размер отрицательный
        Examples:
            >>> machine = CoffeeMachine("Philips", 500, 200)
            >>> machine.make_coffee("espresso", 50)
            True
        """
        ...
    def refill_water(self, amount_ml: int) -> int:
        """
        Пополняет запас воды в кофемашине.
        Args:
            amount_ml (int): Количество воды для добавления в миллилитрах
        Returns:
            int: Новый уровень воды
        Raises:
            ValueError: Если количество воды отрицательное
        Examples:
            >>> machine = CoffeeMachine("Bosch", 300, 150)
            >>> new_water = machine.refill_water(200)
            >>> new_water
            500
        """
        ...
    def clean(self) -> str:
        """
        Выполняет процесс очистки кофемашины.
        Returns:
            str: Сообщение о результате очистки
        Examples:
            >>> machine = CoffeeMachine("Siemens", 800, 400)
            >>> result = machine.clean()
            >>> "очистка" in result.lower()
            True
        """
        ...
# TODO работоспособность экземпляров класса проверить с помощью doctest
if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)

