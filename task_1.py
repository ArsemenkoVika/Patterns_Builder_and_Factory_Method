class Renovation:
    def __init__(self):
        self.steps = []

    def add_step(self, step):
        self.steps.append(step)

    def __str__(self):
        return "Выполненные работы: " + ", ".join(self.steps)


class Builder:
    def __init__(self):
        self.renovation = Renovation()

    def reset(self):
        self.renovation = Renovation()


class Tiler(Builder): # плиточник
    def work_1(self): self.renovation.add_step("подготовка пола")
    def work_2(self): self.renovation.add_step("укладка плитки")

class Finisher(Builder): # Отделочник
    def work_1(self): self.renovation.add_step("нанести шпаклевку")
    def work_2(self): self.renovation.add_step("оштукатурить стены")

class Painter(Builder): # маляр
    def work_1(self): self.renovation.add_step("загрунтовать стену")
    def work_2(self): self.renovation.add_step("покрасить стену")


class Foreman:
    def __init__(self):
        self._builder = None

    @property
    def builder(self):
        return self._builder

    @builder.setter
    def builder(self, builder):
        self._builder = builder

    def make_floors(self, tiler):
        self.builder = tiler
        self.builder.work_1()
        self.builder.work_2()

    def level_walls(self, finisher):
        self.builder = finisher
        self.builder.work_1()
        self.builder.work_2()


    def paint_walls(self, painter):
        self.builder = painter
        self.builder.work_1()
        self.builder.work_2()

    def turnkey_works(self, tiler, finisher, painter):
        print("--- Начинаем работы под ключ ---")
        self.make_floors(tiler)
        self.level_walls(finisher)
        self.paint_walls(painter)

# проверка
if __name__ == "__main__":
    foreman = Foreman()
    tiler = Tiler()
    finisher = Finisher()
    painter = Painter()

    foreman.turnkey_works(tiler, finisher, painter)
    print(tiler.renovation)
    print(finisher.renovation)
    print(painter.renovation)