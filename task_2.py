class Pasta:
    def __init__(self):
        self.type = ""
        self.sauce = ""
        self.filling = ""
        self.additions = ""

    def __str__(self):
        return f"Паста: {self.type}, Соус: {self.sauce}, Начинка: {self.filling}, Добавки: {self.additions}"

class Carbonara(Pasta):
    def __init__(self):
        self.type = "Спагетти"
        self.sauce = "Сливочный"
        self.filling = "Бекон"
        self.additions = "Сыр Пармезан"

class Bolognese(Pasta):
    def __init__(self):
        self.type = "Феттуччине"
        self.sauce = "Томатный мясной"
        self.filling = "Говяжий фарш"
        self.additions = "Базилик"

class Pesto(Pasta):
    def __init__(self):
        self.type = "Пенне"
        self.sauce = "Песто"
        self.filling = "Кедровые орехи"
        self.additions = "Чеснок"


class PastaFactory:
    @staticmethod
    def create_pasta(pasta_type):
        if pasta_type.lower() == "карбонара":
            return Carbonara()
        elif pasta_type.lower() == "болоньезе":
            return Bolognese()
        elif pasta_type.lower() == "песто":
            return Pesto()
        else:
            return "Неизвестный тип пасты"


# Проверка
if __name__ == "__main__":
    factory = PastaFactory()
    p1 = factory.create_pasta("карбонара")
    p2 = factory.create_pasta("болоньезе")
    p3 = factory.create_pasta("песто")

    print(p1)
    print(p2)
    print(p3)

