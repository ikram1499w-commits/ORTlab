from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor


# ==========================
# Создание презентации
# ==========================

prs = Presentation()

prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)


# Цвета

BACKGROUND = RGBColor(10, 15, 30)
WHITE = RGBColor(255, 255, 255)
BLUE = RGBColor(0, 180, 255)
GREEN = RGBColor(50, 220, 120)
GRAY = RGBColor(180, 190, 210)


# ==========================
# Функции дизайна
# ==========================

def set_background(slide):

    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0,
        0,
        prs.slide_width,
        prs.slide_height
    )

    bg.fill.solid()
    bg.fill.fore_color.rgb = BACKGROUND
    bg.line.fill.background()



def add_text(
        slide,
        text,
        x,
        y,
        w,
        h,
        size=20,
        color=WHITE,
        bold=False):

    box = slide.shapes.add_textbox(
        Inches(x),
        Inches(y),
        Inches(w),
        Inches(h)
    )

    frame = box.text_frame

    frame.word_wrap = True

    p = frame.paragraphs[0]

    p.text = text

    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color



def title(slide, text, subtitle=""):

    add_text(
        slide,
        text,
        0.6,
        0.35,
        8,
        0.6,
        36,
        WHITE,
        True
    )

    if subtitle:

        add_text(
            slide,
            subtitle,
            0.6,
            1.05,
            10,
            0.4,
            18,
            BLUE
        )



def bullet_box(slide, items):

    y = 1.8

    for item in items:

        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(0.7),
            Inches(y),
            Inches(5.8),
            Inches(0.55)
        )

        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(25,35,60)

        box.line.color.rgb = BLUE


        add_text(
            slide,
            "✓ " + item,
            0.9,
            y+0.08,
            5.3,
            0.3,
            18
        )

        y += 0.75



def card(slide, text, x, y):

    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x),
        Inches(y),
        Inches(2.3),
        Inches(1.1)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(25,35,60)

    shape.line.color.rgb = GREEN


    add_text(
        slide,
        text,
        x+0.15,
        y+0.25,
        2,
        0.6,
        17,
        WHITE,
        True
    )



def new_slide():

    slide = prs.slides.add_slide(
        prs.slide_layouts[6]
    )

    set_background(slide)

    return slide



# ==========================
# Слайд 1
# ==========================

slide = new_slide()

title(
    slide,
    "ORTify",
    "ИИ-платформа подготовки к ОРТ"
)

add_text(
    slide,
    "Персональный AI-репетитор\n"
    "для школьников Кыргызстана",
    0.8,
    2,
    5,
    1,
    28,
    WHITE,
    True
)


card(slide,"AI",8,2)
card(slide,"ОРТ",10.5,2)

add_text(
    slide,
    "Подготовка быстрее.\nУмнее.\nДоступнее.",
    8,
    4,
    4,
    1,
    22,
    GREEN,
    True
)



# ==========================
# Слайд 2
# ==========================

slide=new_slide()

title(
    slide,
    "Проблема",
    "Почему ученики плохо готовятся к ОРТ"
)


bullet_box(
    slide,
    [
        "Нет понятного плана подготовки",
        "Репетиторы стоят дорого",
        "Нет анализа слабых мест",
        "Много времени тратится зря"
    ]
)



# ==========================
# Слайд 3
# ==========================

slide=new_slide()

title(
    slide,
    "Решение",
    "ORTify превращает подготовку в персональный процесс"
)

bullet_box(
    slide,
    [
        "Пробные тесты ОРТ",
        "ИИ-анализ ошибок",
        "Персональный план обучения",
        "Отслеживание прогресса",
        "Подготовка с телефона"
    ]
)



# ==========================
# Слайд 4
# ==========================

slide=new_slide()

title(
    slide,
    "Трэкшн продукта",
    "Первые результаты"
)


card(slide,"MVP\nсоздан",1,2)

card(slide,"50\nучеников",4,2)

card(slide,"80%\nинтерес",7,2)

card(slide,"Первые\nтестеры",10,2)



# ==========================
# Слайд 5
# ==========================

slide=new_slide()

title(
    slide,
    "Финансовый трэкшн",
    "Путь к первой выручке"
)


bullet_box(
    slide,
    [
        "$0 сейчас",
        "Июль — Beta запуск",
        "Август — Feedback",
        "Сентябрь — подписка",
        "Октябрь — школы"
    ]
)



# ==========================
# Слайд 6
# ==========================

slide=new_slide()

title(
    slide,
    "Конкурентное преимущество"
)


bullet_box(
    slide,
    [
        "Специализация на ОРТ",
        "ИИ-помощник",
        "Персонализация",
        "Цена ниже репетитора"
    ]
)



# ==========================
# Слайд 7
# ==========================

slide=new_slide()

title(
    slide,
    "Бизнес-модель"
)


card(slide,"299-499\nсом/мес",1,2)

card(slide,"Premium\nтесты",4,2)

card(slide,"B2B\nшколы",7,2)



# ==========================
# Слайд 8
# ==========================

slide=new_slide()

title(
    slide,
    "Рынок",
    "Большая возможность масштабирования"
)


bullet_box(
    slide,
    [
        "Десятки тысяч выпускников ежегодно",
        "Все старшеклассники Кыргызстана",
        "Расширение: IELTS и SAT"
    ]
)



# ==========================
# Слайд 9
# ==========================

slide=new_slide()

title(
    slide,
    "Команда"
)


bullet_box(
    slide,
    [
        "CEO — развитие продукта",
        "CTO — технология",
        "Product Manager — пользователи",
        "Методист — материалы"
    ]
)



# ==========================
# Слайд 10
# ==========================

slide=new_slide()

title(
    slide,
    "Ask",
    "Запрашиваем $10 000 инвестиций"
)


bullet_box(
    slide,
    [
        "Разработка платформы",
        "Серверы",
        "Маркетинг",
        "Тестовая база",
        "Мобильное приложение"
    ]
)


add_text(
    slide,
    "ORTify\n"
    "Будущее подготовки к ОРТ начинается сегодня",
    7.5,
    4.8,
    5,
    1,
    22,
    GREEN,
    True
)



# ==========================
# Сохранение
# ==========================

prs.save(
    "ORTify_Pitch_Deck.pptx"
)


print(
    "Готово! Файл ORTify_Pitch_Deck.pptx создан"
)