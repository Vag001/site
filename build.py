# -*- coding: utf-8 -*-
"""Генератор: услуги -> страницы. Данные -> index.html + usluga-*.html."""
import json, re, random, os
from urllib.parse import quote

# ---------------------------------------------------------------- машины
# name, spec, price, unit, meta, [services]
DATA = [
 ("Экскаватор-погрузчик 1 м³","ковш 1 м³","18 500 ₽","смена","2,4 км · оператор с допусками",["zemlyanye","pogruzka"]),
 ("Экскаватор полноповоротный","ковш 0,8 м³","22 000 ₽","смена","8,3 км · колёсный",["zemlyanye"]),
 ("Экскаватор гусеничный","5 т · ковш 0,25 м³","16 500 ₽","смена","5,7 км · мини",["zemlyanye"]),
 ("Фронтальный погрузчик 2,5 м³","ковш 2,5 м³","23 500 ₽","смена","7,4 км · фронтальный ковш",["pogruzka","zemlyanye"]),
 ("Фронтальный погрузчик 3 м³","ковш 3 м³","27 000 ₽","смена","12,1 км · для больших объёмов",["pogruzka","zemlyanye"]),
 ("Мини-погрузчик 0,5 м³","г/п 1 т","17 500 ₽","смена","1,9 км · ковш и гидромолот",["zemlyanye","pogruzka"]),
 ("Горизонтальное бурение (ГНБ)","прокол до 40 м","18 000 ₽","смена","7,2 км · под дорогой",["zemlyanye"]),
 ("Вибропогружатель","усилие 60 т","28 000 ₽","смена","6,9 км · для шпунта",["zemlyanye"]),
 ("Сваебой","свая до 12 м","35 000 ₽","смена","14,2 км · дизельный",["zemlyanye"]),
 ("Буровая установка","глубина 30 м","30 000 ₽","смена","11,5 км · шнековая",["zemlyanye"]),
 ("Мульчер","захват 2 м","28 000 ₽","смена","16,8 км · на гусеницах",["zemlyanye"]),
 ("Самосвал 15 м³","кузов 15 м³","16 500 ₽","смена","4,6 км · маневренный",["vyvoz","syphuchie"]),
 ("Самосвал 25 м³","кузов 25 м³","22 000 ₽","смена","9,1 км · для больших объёмов",["vyvoz","syphuchie"]),
 ("Самосвал 30 м³","кузов 30 м³","26 000 ₽","смена","11,2 км · для больших объёмов",["vyvoz","syphuchie"]),
 ("Самосвал 35 м³","кузов 35 м³","29 000 ₽","смена","14,7 км · максимальный кузов",["vyvoz","syphuchie"]),
 ("Автовышка 22 м","высота 22 м","21 000 ₽","смена","6,2 км · оператор в люльке",["podem"]),
 ("Автовышка 28 м","высота 28 м","26 000 ₽","смена","11,4 км · для высотных работ",["podem"]),
 ("Длинномер 13 м","13 м · 20 т","18 000 ₽","рейс","6,4 км · борт, аппарели",["gruzoperevozki"]),
 ("Трал 60 т","60 т · длина 15 м","32 000 ₽","смена","24,0 км · низкорамный",["gruzoperevozki","perevozka"]),
 ("Низкорамник 30 т","30 т · длина 11 м","21 000 ₽","смена","16,3 км · для мини-техники",["gruzoperevozki","perevozka"]),
 ("Бункеровоз 20 м³","бункер 20 м³","14 000 ₽","рейс","7,8 км · вывоз мусора",["vyvoz"]),
 ("Мини-погрузчик 0,4 м³","г/п 0,9 т","16 000 ₽","смена","5,3 км · ковш и щётка",["pogruzka","zemlyanye"]),
 ("Экскаватор-погрузчик 1,3 м³","ковш 1,2 м³","21 000 ₽","смена","12,8 км · с гидромолотом",["pogruzka","zemlyanye"]),
 ("Каток","10 т · вибро","14 000 ₽","смена","7,2 км · грунтовый",["dorozhnye"]),
 ("Асфальтоукладчик","ширина 5 м","32 000 ₽","смена","18,4 км · гусеничный",["dorozhnye"]),
 ("Грейдер","отвал 3,7 м","26 000 ₽","смена","21,0 км · самоходный",["dorozhnye"]),
 ("Бетононасос","подача 38 м","45 000 ₽","смена","15,7 км · стационарный",["dorozhnye"]),
 ("Автовышка 18 м","высота 18 м","17 000 ₽","смена","3,8 км · оператор в люльке",["podem"]),
 ("Автокран 25 т","25 т · стрела 21 м","24 000 ₽","смена","7,5 км · с оператором",["podem"]),
 ("Самосвал 20 м³","кузов 20 м³","19 500 ₽","смена","5,1 км · вывоз по ОССиГ",["vyvoz","syphuchie"]),
 ("Бункеровоз 8 м³","бункер 8 м³","9 500 ₽","рейс","4,2 км · вывоз мусора",["vyvoz"]),
 ("Грузовик 1,5 т","1,5 т · 12 м³","6 500 ₽","смена","3,1 км · 3,0 × 2,0 × 2,0 м · тент",["gruzoperevozki"]),
 ("Грузовик 5 т","5 т · 32 м³","12 500 ₽","смена","4,7 км · 6,2 × 2,3 × 2,3 м · тент",["gruzoperevozki"]),
 ("Грузовик 10 т","10 т · 48 м³","17 000 ₽","смена","7,8 км · 8,0 × 2,4 × 2,5 м · тент",["gruzoperevozki"]),
 ("Фура 20 т","20 т · 82 м³","28 000 ₽","смена","12,6 км · 13,6 × 2,45 × 2,7 м · тент",["gruzoperevozki"]),
 ("Автоманипулятор 10 т","10 т · стрела 8 м","21 000 ₽","смена","6,1 км · борт 6,2 м",["gruzoperevozki","pogruzka"]),
 ("Трал 40 т","40 т · длина 13 м","25 000 ₽","смена","19,5 км · низкорамный",["gruzoperevozki","perevozka"]),
 ("Рефрижератор 20 т","20 т · −18 °C","30 000 ₽","смена","13,9 км · 13,6 × 2,45 × 2,7 м",["gruzoperevozki"]),
 ("Бетономиксер 8 м³","барабан 8 м³","от 45 000 ₽","рейс","12,3 км · доставка бетона",["gruzoperevozki"]),
 ("Бетономиксер 6 м³","барабан 6 м³","от 36 000 ₽","рейс","8,7 км · доставка бетона",["gruzoperevozki"]),
 ("Негабарит","до 40 т","по запросу","рейс","17,0 км · с разрешениями",["gruzoperevozki"]),
 ("Такелаж","до 20 т","по запросу","смена","9,8 км · бригада с оснасткой",["gruzoperevozki"]),
 ("Ассенизатор 4 м³","бочка 4 м³","7 000 ₽","выезд","9,4 км · септик и биотуалет",["kommunal"]),
 ("Подметально-уборочная","бункер 2 м³","12 000 ₽","смена","6,9 км · с водителем",["kommunal"]),
 ("Поливомоечная","цистерна 6 м³","10 000 ₽","смена","8,1 км · с водителем",["kommunal"]),
 ("Эвакуатор","до 3,5 т","5 000 ₽","выезд","5,5 км · круглосуточно",["kommunal"]),
 ("Дизель-генератор","30 кВт","4 500 ₽","сутки","2,6 км · с заправкой",["oborudovanie"]),
 ("Световая башня","освещение 2000 м²","3 500 ₽","сутки","5,4 км · дизельная",["oborudovanie"]),
 ("Компрессор","10 бар · 5 м³/мин","4 000 ₽","сутки","6,7 км · дизельный",["oborudovanie"]),
 ("Сварочный агрегат","300 А","3 000 ₽","сутки","3,9 км · дизельный",["oborudovanie"]),
 ("Мотопомпа","1000 л/мин","2 500 ₽","сутки","4,1 км · для водоотлива",["oborudovanie"]),
 ("Заправка топливом","до 5000 л","3 000 ₽","выезд","8,1 км · в пределах города · на объект",["oborudovanie"]),
 ("Бытовка","6 × 2,4 м","28 000 ₽","месяц","3,3 км · с доставкой · утеплённая",["oborudovanie"]),
 ("Морской контейнер 40 футов","40 футов · склад","21 000 ₽","месяц","5,2 км · под склад",["oborudovanie"]),
 ("Ёмкость для воды 5 м³","5 м³ · пластик","12 000 ₽","месяц","4,1 км · под воду",["oborudovanie"]),
 ("Ёмкость для топлива 3 м³","3 м³ · сталь","18 000 ₽","месяц","7,6 км · под дизель",["oborudovanie"]),
 ("Морской контейнер 20 футов","6 × 2,4 м","12 000 ₽","месяц","4,8 км · с доставкой · склад",["oborudovanie"]),
 ("Биотуалет","1 кабина · с обслуживанием","9 000 ₽","месяц","5,9 км · с обслуживанием",["oborudovanie"]),
 ("Строительные леса","высота до 20 м","12 000 ₽","месяц","6,2 км · с монтажом",["oborudovanie"]),
 ("Опалубка","комплект на 100 м²","15 000 ₽","месяц","9,4 км · с доставкой",["oborudovanie"]),
 ("Чистка колодцев","глубина до 8 м","6 000 ₽","выезд","10,2 км · с видеоинспекцией",["spetraboty"]),
 ("Бурение скважин","глубина до 60 м","по запросу","выезд","22,0 км · с обсадкой",["spetraboty"]),
 ("Спил деревьев","высота до 25 м","12 000 ₽","смена","8,8 км · с автовышкой",["spetraboty"]),
 ("Ремонт техники на выезде","диагностика","по запросу","выезд","в пределах города · выездной мастер",["spetraboty"]),
]

ATT = {
 "Экскаватор-погрузчик 1 м³": ["ковш","гидромолот"],
 "Экскаватор полноповоротный": ["ковш","гидромолот","гидроножницы"],
 "Экскаватор гусеничный": ["ковш","гидромолот"],
 "Мини-погрузчик 0,5 м³": ["ковш","гидромолот","щётка"],
 "Автокран 25 т": ["крюк","грейфер"],
 "Автоманипулятор 10 т": ["борт","люлька"],
 "Самосвал 20 м³": ["ОССиГ"],
 "Ассенизатор 4 м³": ["шланг 30 м"],
}

# ---------------------------------------------------------------- услуги
PACKAGES = [
 ("Вывоз грунта","1 экскаватор + 8 самосвалов","Копка, погрузка и вывоз за один день. Техника едет вместе — простой не оплачивается.","от 145 000 ₽"),
 ("Асфальтирование","1 асфальтоукладчик + 2 катка + 3 самосвала","Укладка от 300 м². Бригада с мастером, материал отдельно.","от 180 000 ₽"),
 ("Земляные работы","1 экскаватор + 1 фронтальный погрузчик + 4 самосвала","Планировка участка и вывоз лишнего грунта одним комплектом.","от 98 000 ₽"),
 ("Монтаж и подъём","2 автовышки + 1 автокран","Фасадные работы и монтаж конструкций. Стропальщики по договорённости.","от 65 000 ₽"),
]

SERVICES = [
 ("zemlyanye","Земляные работы","Экскаваторы, погрузчики, сваебой, буровая. Копка, планировка, снос.","exc","от 16 500 ₽"),
 ("pogruzka","Погрузка и разгрузка","Загрузить самосвал, поднять груз, отодвинуть. Работа на час, без полной смены.","exc","от 5 000 ₽"),
 ("dorozhnye","Дорожные и бетонные работы","Каток, асфальтоукладчик, грейдер, бетононасос.","roller","от 14 000 ₽"),
 ("podem","Подъём и монтаж","Автовышки и автокраны с оператором. Монтаж, фасады, освещение.","crane","от 17 000 ₽"),
 ("vyvoz","Вывоз грунта и мусора","Самосвалы и бункеровозы. Вывоз по ОССиГ, талоны, полигоны.","truck","от 9 500 ₽"),
 ("syphuchie","Доставка сыпучих","Песок, щебень, ПГС, чернозём, керамзит. Самосвалом, на объект.","box","от 4 500 ₽"),
 ("perevozka","Перевозка техники","Трал и низкорамник. Доставить технику на объект и увезти.","truck","от 25 000 ₽"),
 ("gruzoperevozki","Грузоперевозки","От грузовика до фуры. Тент, борт, рефрижератор, манипулятор.","truck","от 6 500 ₽"),
 ("kommunal","Коммунальные работы","Ассенизатор, уборка, полив, эвакуатор.","tank","от 5 000 ₽"),
 ("oborudovanie","Оборудование","Генераторы, компрессоры, бытовки, контейнеры, леса, опалубка.","bolt","от 1 200 ₽"),
 ("spetraboty","Специальные работы","Колодцы, бурение, спил деревьев, ремонт техники.","hammer","от 6 000 ₽"),
 ("avtopark","Автопарк","Комплект техники под задачу: экскаватор и самосвалы, асфальтовая бригада.","truck","по запросу"),
]

ICON24 = {
 'truck': '<rect x="2" y="9" width="12" height="7" rx="1.5"/><path d="M14 16v-5h4l3 4v1h-7"/><circle cx="6" cy="18" r="1.7"/><circle cx="11" cy="18" r="1.7"/><circle cx="18" cy="18" r="1.7"/>',
 'exc': '<rect x="3" y="11" width="8" height="5" rx="1.5"/><path d="M11 12l6-5"/><path d="M17 7l-2 6"/><path d="M15 13h4v3h-4z"/><circle cx="5" cy="17.5" r="1.6"/><circle cx="9" cy="17.5" r="1.6"/>',
 'crane': '<path d="M3 19h9"/><path d="M7 19V7l10-4"/><path d="M17 3v5"/><rect x="15" y="8" width="4" height="3" rx="1"/>',
 'bolt': '<path d="M13 2L6 13h5l-1 9 7-11h-5z"/>',
 'hammer': '<rect x="9" y="2" width="7" height="5" rx="1.5"/><path d="M12.5 7v13"/>',
 'roller': '<rect x="2" y="10" width="9" height="4" rx="1.5"/><circle cx="15" cy="15" r="4"/><circle cx="5" cy="16" r="1.6"/>',
 'tank': '<rect x="2" y="8" width="12" height="6" rx="3"/><path d="M14 14v-4h4l3 4"/><circle cx="6" cy="16" r="1.6"/><circle cx="12" cy="16" r="1.6"/><circle cx="18" cy="16" r="1.6"/>',
 'box': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18"/>',
}

def icon24(k):
    return ('<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + ICON24[k] + '</svg>')

MACH_ICON = {
 'truck':   '<rect x="6" y="26" width="44" height="16" rx="3" fill="currentColor" stroke="none"/><path d="M50 32h14l10 10H50z" fill="currentColor" stroke="none"/><circle cx="20" cy="46" r="6"/><circle cx="44" cy="46" r="6"/><circle cx="64" cy="46" r="6"/>',
 'dump':    '<path d="M6 44l4-16h34l8 16z" fill="currentColor" stroke="none"/><path d="M52 44V34h10l8 10z" fill="currentColor" stroke="none"/><path d="M44 28l4-12h20l4 12" fill="none"/><circle cx="20" cy="46" r="6"/><circle cx="50" cy="46" r="6"/>',
 'van':     '<rect x="8" y="18" width="50" height="26" rx="4" fill="currentColor" stroke="none"/><path d="M58 30h12l10 14H58z" fill="currentColor" stroke="none"/><circle cx="22" cy="46" r="6"/><circle cx="58" cy="46" r="6"/>',
 'exc':     '<rect x="12" y="28" width="30" height="14" rx="3" fill="currentColor" stroke="none"/><rect x="40" y="20" width="12" height="12" rx="2" fill="currentColor" stroke="none"/><path d="M44 28L64 10" stroke-width="5"/><path d="M64 10l6 14" stroke-width="5"/><path d="M62 26h14l-2 10H64z" fill="currentColor" stroke="none"/><circle cx="24" cy="46" r="6"/><circle cx="42" cy="46" r="6"/>',
 'exc_load':'<rect x="10" y="30" width="26" height="12" rx="3" fill="currentColor" stroke="none"/><rect x="30" y="22" width="10" height="10" rx="2" fill="currentColor" stroke="none"/><path d="M34 30L52 14" stroke-width="5"/><path d="M52 14l10 14" stroke-width="5"/><path d="M50 26h16l-2 12H52z" fill="currentColor" stroke="none"/><circle cx="20" cy="46" r="6"/><circle cx="36" cy="46" r="6"/>',
 'loader':  '<rect x="16" y="28" width="28" height="14" rx="3" fill="currentColor" stroke="none"/><rect x="36" y="18" width="10" height="12" rx="2" fill="currentColor" stroke="none"/><path d="M42 32L64 18" stroke-width="5"/><path d="M64 18l6 22" stroke-width="5"/><path d="M60 38h20v12H62z" fill="currentColor" stroke="none"/><circle cx="24" cy="46" r="6"/><circle cx="42" cy="46" r="6"/>',
 'mini':    '<rect x="28" y="26" width="26" height="14" rx="4" fill="currentColor" stroke="none"/><rect x="36" y="16" width="14" height="12" rx="3" fill="currentColor" stroke="none"/><path d="M26 34L10 22v16" stroke-width="5"/><circle cx="32" cy="46" r="6"/><circle cx="50" cy="46" r="6"/>',
 'crane':   '<rect x="6" y="34" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M30 40L68 12" stroke-width="5"/><rect x="62" y="6" width="24" height="10" rx="3" fill="currentColor" stroke="none"/><path d="M68 16v10" stroke-width="3"/><path d="M64 26h8v8h-8z" fill="currentColor" stroke="none"/><circle cx="16" cy="48" r="6"/><circle cx="32" cy="48" r="6"/>',
 'lift':    '<rect x="6" y="36" width="30" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M28 40L62 10" stroke-width="5"/><rect x="58" y="6" width="26" height="10" rx="3" fill="currentColor" stroke="none"/><circle cx="16" cy="50" r="6"/><circle cx="32" cy="50" r="6"/>',
 'manip':   '<rect x="6" y="32" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M14 32V24h14l22-10" stroke-width="5"/><path d="M50 14l8 14" stroke-width="4"/><path d="M56 28h8v8h-8z" fill="currentColor" stroke="none"/><circle cx="16" cy="48" r="6"/><circle cx="32" cy="48" r="6"/>',
 'trawl':   '<path d="M6 44h84" stroke-width="5"/><path d="M14 44V30h20v14" fill="currentColor" stroke="none"/><path d="M46 42V32h26v10" fill="currentColor" stroke="none"/><circle cx="26" cy="48" r="6"/><circle cx="52" cy="48" r="6"/><circle cx="76" cy="48" r="6"/>',
 'long':    '<path d="M4 46h88" stroke-width="5"/><rect x="8" y="28" width="76" height="12" rx="2" fill="currentColor" stroke="none"/><circle cx="20" cy="50" r="6"/><circle cx="66" cy="50" r="6"/>',
 'roller':  '<rect x="8" y="24" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><circle cx="58" cy="38" r="12"/><circle cx="18" cy="46" r="6"/>',
 'paver':   '<rect x="8" y="28" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M42 34h22l12 8v8H42z" fill="currentColor" stroke="none"/><circle cx="18" cy="48" r="6"/><circle cx="36" cy="48" r="6"/>',
 'grader':  '<path d="M4 42h84" stroke-width="5"/><rect x="12" y="24" width="34" height="12" rx="3" fill="currentColor" stroke="none"/><path d="M46 36h20l-6 14H54z" fill="currentColor" stroke="none"/><circle cx="22" cy="46" r="6"/><circle cx="50" cy="46" r="6"/><circle cx="76" cy="46" r="6"/>',
 'pump':    '<rect x="6" y="34" width="30" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M20 34L58 8l8 12" stroke-width="5"/><path d="M66 20l-4 10" stroke-width="4"/><circle cx="14" cy="48" r="6"/><circle cx="30" cy="48" r="6"/>',
 'mixer':   '<rect x="4" y="38" width="64" height="10" rx="3" fill="currentColor" stroke="none"/><rect x="52" y="24" width="14" height="14" rx="2" fill="currentColor" stroke="none"/><path d="M66 28h6l6 10H66z" fill="currentColor" stroke="none"/><ellipse cx="30" cy="24" rx="18" ry="11" transform="rotate(-28 30 24)" fill="currentColor" stroke="none"/><path d="M10 34l-4 8h10" stroke-width="4" fill="none"/><circle cx="16" cy="48" r="6"/><circle cx="44" cy="48" r="6"/><circle cx="70" cy="48" r="6"/>',
 'pile':    '<rect x="6" y="38" width="28" height="12" rx="3" fill="currentColor" stroke="none"/><path d="M34 40V8" stroke-width="5"/><rect x="38" y="6" width="30" height="10" rx="3" fill="currentColor" stroke="none"/><path d="M46 20v28" stroke-width="5"/><circle cx="14" cy="48" r="6"/><circle cx="30" cy="48" r="6"/>',
 'drill':   '<rect x="8" y="34" width="38" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M46 38L66 22" stroke-width="5"/><path d="M64 26l6 18" stroke-width="5"/><path d="M68 46v12" stroke-width="4"/><circle cx="18" cy="48" r="6"/><circle cx="36" cy="48" r="6"/>',
 'hdd':     '<rect x="8" y="30" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M42 38h34" stroke-width="5"/><path d="M76 30l10 8-10 8" fill="none"/><circle cx="20" cy="48" r="6"/><circle cx="36" cy="48" r="6"/>',
 'mulch':   '<rect x="8" y="30" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M42 34l18-10 6 14" stroke-width="5"/><circle cx="55" cy="40" r="9"/><circle cx="18" cy="48" r="6"/><circle cx="36" cy="48" r="6"/>',
 'tank':    '<rect x="8" y="20" width="40" height="18" rx="9" fill="currentColor" stroke="none"/><path d="M48 38V26h10l10 12" stroke-width="4"/><circle cx="18" cy="44" r="6"/><circle cx="38" cy="44" r="6"/><circle cx="60" cy="44" r="6"/>',
 'sweeper': '<rect x="8" y="26" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M42 32h20l10 8H42z" fill="currentColor" stroke="none"/><circle cx="26" cy="46" r="8"/><circle cx="68" cy="46" r="7"/>',
 'water':   '<rect x="8" y="24" width="34" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M42 30h20l8 8H42z" fill="currentColor" stroke="none"/><path d="M18 24v-8h12v8" fill="currentColor" stroke="none"/><circle cx="18" cy="44" r="6"/><circle cx="40" cy="44" r="6"/>',
 'tow':     '<rect x="6" y="32" width="30" height="14" rx="3" fill="currentColor" stroke="none"/><path d="M36 36l18-12" stroke-width="5"/><path d="M54 24v12" stroke-width="4"/><rect x="48" y="12" width="24" height="10" rx="3" fill="currentColor" stroke="none"/><circle cx="16" cy="48" r="6"/><circle cx="32" cy="48" r="6"/>',
 'bolt':    '<path d="M52 6L26 36h16l-6 24 28-34H47z" fill="currentColor" stroke="none"/>',
 'gen':     '<rect x="14" y="20" width="52" height="26" rx="4" fill="currentColor" stroke="none"/><path d="M32 28l10 8-8 2 4 8" stroke="#fff" stroke-width="3" fill="none"/><path d="M66 30h10v8h-10z" fill="currentColor" stroke="none"/><circle cx="20" cy="48" r="6"/><circle cx="44" cy="48" r="6"/>',
 'tower':   '<rect x="10" y="38" width="30" height="12" rx="3" fill="currentColor" stroke="none"/><path d="M36 38V10" stroke-width="5"/><circle cx="36" cy="10" r="7" fill="currentColor" stroke="none"/><path d="M52 4l10 10M56 18l12 4M18 32l-8-6" stroke-width="3"/><circle cx="18" cy="48" r="6"/>',
 'comp':    '<rect x="10" y="24" width="50" height="22" rx="4" fill="currentColor" stroke="none"/><circle cx="34" cy="35" r="10" fill="none" stroke="#fff" stroke-width="3"/><path d="M12 16h18v8H12z" fill="currentColor" stroke="none"/><circle cx="14" cy="48" r="5"/><circle cx="58" cy="48" r="5"/>',
 'weld':    '<rect x="24" y="24" width="42" height="22" rx="4" fill="currentColor" stroke="none"/><circle cx="52" cy="35" r="9" fill="none" stroke="#fff" stroke-width="3"/><path d="M14 10l12 12M2 18l10 8" stroke-width="4"/><circle cx="16" cy="48" r="5"/><circle cx="40" cy="48" r="5"/>',
 'motorpump':'<rect x="22" y="22" width="38" height="22" rx="4" fill="currentColor" stroke="none"/><circle cx="41" cy="33" r="9" fill="none" stroke="#fff" stroke-width="3"/><path d="M22 26h8v10h-8z" fill="currentColor" stroke="none"/><rect x="6" y="36" width="16" height="12" rx="2" fill="currentColor" stroke="none"/>',
 'fuel':    '<rect x="8" y="24" width="34" height="18" rx="9" fill="currentColor" stroke="none"/><path d="M42 34h16l10 8H42z" fill="currentColor" stroke="none"/><path d="M58 30V20" stroke-width="4"/><circle cx="18" cy="46" r="6"/><circle cx="38" cy="46" r="6"/><circle cx="60" cy="46" r="6"/>',
 'cabin':   '<rect x="12" y="14" width="60" height="28" rx="3" fill="currentColor" stroke="none"/><path d="M12 24h60" stroke="#fff" stroke-width="2.6"/><path d="M40 24v18" stroke="#fff" stroke-width="2.6"/><circle cx="32" cy="46" r="6"/><circle cx="56" cy="46" r="6"/>',
 'container':'<rect x="10" y="14" width="72" height="30" rx="3" fill="currentColor" stroke="none"/><path d="M26 14v30M42 14v30M58 14v30" stroke="#fff" stroke-width="2.6"/>',
 'toilet':  '<rect x="26" y="12" width="36" height="32" rx="4" fill="currentColor" stroke="none"/><path d="M26 24h36" stroke="#fff" stroke-width="2.6"/><circle cx="44" cy="34" r="3.5" fill="#fff" stroke="none"/><path d="M18 46h52" stroke-width="5"/>',
 'tank2':   '<rect x="14" y="18" width="56" height="26" rx="13" fill="currentColor" stroke="none"/><path d="M30 18v26M54 18v26" stroke="#fff" stroke-width="2.6"/><path d="M22 44h40" stroke-width="5"/>',
 'scaffold':'<path d="M12 12h64M12 30h64M12 48h64M20 12v36M40 12v36M60 12v36" stroke-width="5"/>',
 'formwork':'<rect x="10" y="20" width="68" height="26" rx="2" fill="currentColor" stroke="none"/><path d="M26 20v26M44 20v26M62 20v26" stroke="#fff" stroke-width="2.6"/>',
 'well':    '<ellipse cx="42" cy="46" rx="24" ry="9" fill="currentColor" stroke="none"/><path d="M18 46V14h48v32" stroke-width="5"/><path d="M18 14h48"/><path d="M42 14v16" stroke-width="4"/>',
 'tree':    '<path d="M46 8L26 30h40z" fill="currentColor" stroke="none"/><path d="M38 28h16l-8 10z" fill="currentColor" stroke="none"/><path d="M46 30v16M34 48h24" stroke-width="5"/>',
 'skip':    '<rect x="8" y="24" width="48" height="20" rx="2" fill="currentColor" stroke="none"/><path d="M56 30h14l10 10H56z" fill="currentColor" stroke="none"/><circle cx="20" cy="48" r="6"/><circle cx="44" cy="48" r="6"/><circle cx="68" cy="48" r="6"/>',
 'wrench':  '<path d="M60 8l-8 8a8 8 0 10-10 10l.1 2L14 54a4 4 0 005 5l26-28 2 .1a8 8 0 0010-10l-8-8-5 5-5-5z" fill="currentColor" stroke="none"/>',
}

SVC_ICON = {'zemlyanye':'exc','dorozhnye':'roller','podem':'crane','vyvoz':'dump','syphuchie':'truck',
            'gruzoperevozki':'truck','pogruzka':'loader','perevozka':'trawl','kommunal':'tank',
            'oborudovanie':'bolt','spetraboty':'wrench'}

def machine_icon(name, svc_id=''):
    n = (name or '').lower()
    rules = [
        ('экскаватор-погрузчик', 'exc_load'),
        ('экскаватор', 'exc'),
        ('фронтальный погрузчик', 'loader'),
        ('мини-погрузчик', 'mini'),
        ('горизонтальное бурение', 'hdd'),
        ('вибропогружатель', 'pile'),
        ('сваебой', 'pile'),
        ('буровая установка', 'drill'),
        ('бурение скважин', 'drill'),
        ('мульчер', 'mulch'),
        ('самосвал', 'dump'),
        ('автовышка', 'lift'),
        ('длинномер', 'long'),
        ('трал', 'trawl'),
        ('низкорамник', 'trawl'),
        ('бункеровоз', 'skip'),
        ('каток', 'roller'),
        ('асфальтоукладчик', 'paver'),
        ('грейдер', 'grader'),
        ('бетононасос', 'pump'),
        ('автокран', 'crane'),
        ('грузовик', 'truck'),
        ('фура', 'van'),
        ('рефрижератор', 'van'),
        ('автоманипулятор', 'manip'),
        ('бетономиксер', 'mixer'),
        ('негабарит', 'truck'),
        ('такелаж', 'crane'),
        ('ассенизатор', 'tank'),
        ('подметально', 'sweeper'),
        ('поливомоечная', 'water'),
        ('эвакуатор', 'tow'),
        ('дизель-генератор', 'gen'),
        ('световая башня', 'tower'),
        ('компрессор', 'comp'),
        ('сварочный', 'weld'),
        ('мотопомпа', 'motorpump'),
        ('заправка', 'fuel'),
        ('бытовка', 'cabin'),
        ('контейнер', 'container'),
        ('биотуалет', 'toilet'),
        ('ёмкость', 'tank2'),
        ('емкость', 'tank2'),
        ('леса', 'scaffold'),
        ('опалубка', 'formwork'),
        ('колодц', 'well'),
        ('спил', 'tree'),
        ('ремонт', 'wrench'),
    ]
    for key, icon in rules:
        if key in n:
            return MACH_ICON[icon]
    return MACH_ICON[SVC_ICON.get(svc_id, 'exc')]

random.seed(11)
items = []
MACHINE_CITY = {
    "Автоманипулятор 10 т": "Южно-Сахалинск",
    "Самосвал 20 м³": "Санкт-Петербург",
    "Экскаватор-погрузчик 1 м³": "Новосибирск",
    "Автовышка 22 м": "Казань",
    "Фура 20 т": "Екатеринбург",
    "Каток": "Краснодар",
    "Длинномер 13 м": "Ростов-на-Дону",
    "Биотуалет": "Омск",
}

for name, spec, price, unit, meta, svcs in DATA:
    items.append({
        "name": name, "svc": svcs, "spec": spec, "price": price, "unit": unit, "meta": meta,
        "city": MACHINE_CITY.get(name, "Москва"),
        "fast": bool(re.match(r"\s*([0-9]+(?:[,.][0-9]+)?)", meta or "") and float(re.match(r"\s*([0-9]+(?:[,.][0-9]+)?)", meta).group(1).replace(",", ".")) <= 5),
        "att": ATT.get(name, []),
        "rating": round(random.uniform(4.5, 5.0), 1),
        "orders": random.randint(6, 74),
        "status": "свободна" if name.strip().endswith(("а","я")) else "свободен",
    })

SVC_BY_ID = {s[0]: s for s in SERVICES}
for s in items:
    s["icon"] = machine_icon(s["name"], s["svc"][0])

# техника, которая не ездит по дорогам общего пользования — везём тралом,
# доставку в обе стороны оплачивает заказчик
DELIVERY = {
  "Экскаватор гусеничный": "14 000 ₽",
  "Экскаватор полноповоротный": "16 000 ₽",
  "Сваебой": "22 000 ₽",
  "Буровая установка": "12 000 ₽",
  "Каток": "10 000 ₽",
  "Асфальтоукладчик": "15 000 ₽",
  "Грейдер": "13 000 ₽",
  "Мульчер": "11 000 ₽",
  "Бетононасос": "18 000 ₽",
}

# минимальный срок заказа: тяжёлую технику не берут на час
MIN_TERM = {
  "Экскаватор гусеничный": "Заказывают от 3 дней",
  "Экскаватор полноповоротный": "Заказывают от 3 дней",
  "Сваебой": "Заказывают от 3 дней",
  "Буровая установка": "Заказывают от 2 дней",
  "Грейдер": "Заказывают от 3 дней",
  "Асфальтоукладчик": "Заказывают от 2 дней",
  "Каток": "Заказывают от суток",
  "Мульчер": "Заказывают от 3 дней",
}

# грузоперевозки: город или межгород
CITY_MODE = {
  "Грузовик 1,5 т": "city",
  "Грузовик 5 т": "city",
  "Грузовик 10 т": "city",
  "Автоманипулятор 10 т": "city",
  "Фура 20 т": "intercity",
  "Рефрижератор 20 т": "intercity",
  "Негабарит": "intercity",
  "Бетономиксер 8 м³": "both",
  "Бетономиксер 6 м³": "both",
  "Такелаж": "both",
}

def kind_of(name):
    n = name.lower()
    if "экскаватор" in n or "погрузчик" in n or "вибропогружатель" in n or "сваебой" in n: return "exc"
    if "самосвал" in n: return "dump"
    if "вышка" in n: return "lift"
    if "кран" in n or "манипулятор" in n: return "crane"
    if "фура" in n or "грузовик" in n or "рефрижератор" in n or "газель" in n: return "truck"
    if "контейнер" in n or "бытовк" in n or "ёмкость" in n or "емкость" in n or "биотуалет" in n or "леса" in n or "опалубк" in n: return "equip"
    return "dump"

ICON_TINT = {
 'zemlyanye':   ('#C2410C', 'linear-gradient(135deg,#fff1e6,#ffe3d1)'),
 'dorozhnye':   ('#0F766E', 'linear-gradient(135deg,#e6f7f5,#d2efec)'),
 'podem':       ('#1D4ED8', 'linear-gradient(135deg,#e8efff,#d5e2ff)'),
 'vyvoz':       ('#7C3AED', 'linear-gradient(135deg,#f1e9ff,#e6d9ff)'),
 'syphuchie':   ('#A16207', 'linear-gradient(135deg,#fff7e0,#ffedc2)'),
 'gruzoperevozki': ('#0369A1', 'linear-gradient(135deg,#e6f4ff,#d3eaff)'),
 'pogruzka':    ('#B45309', 'linear-gradient(135deg,#fff3e0,#ffe8c7)'),
 'perevozka':   ('#0369A1', 'linear-gradient(135deg,#e6f4ff,#d3eaff)'),
 'kommunal':    ('#0E7490', 'linear-gradient(135deg,#e4f6fb,#d2ecf6)'),
 'oborudovanie':('#4D7C0F', 'linear-gradient(135deg,#f0f9e0,#e2f2c4)'),
 'spetraboty':  ('#B91C1C', 'linear-gradient(135deg,#ffecec,#ffd9d9)'),
}

def card(it, svc_id):
    _col, _bg = ICON_TINT.get(it["svc"][0], ('#C2410C', 'linear-gradient(135deg,#fff1e6,#ffe3d1)'))
    r = f'{it["rating"]:.1f}'.replace('.', ',')
    mint = ''
    if it["name"] in MIN_TERM:
        mint = '\n          <div class="mint">⏱ ' + MIN_TERM[it["name"]].lower() + '</div>'
    deliv = ''
    if it["name"] in DELIVERY:
        deliv = '\n          <div class="deliv">На трале · доставка <b>' + DELIVERY[it["name"]] + '</b> в обе стороны</div>'
    fastbadge = '\n          <div class="fast-badge">● Быстрая подача</div>' if it.get("fast") else ''
    fastq = '&fast=1' if it.get("fast") else ''
    att = ''
    if it["att"]:
        att = '\n          <div class="att">' + ''.join(f'<span>{a}</span>' for a in it["att"]) + '</div>'
    return f'''        <article class="card machine" data-name="{it["name"]}" data-city="{it["city"]}" data-mode="{CITY_MODE.get(it["name"], 'both')}" onclick="location.href='ispolnitel.html?m={quote(it["name"])}&p={quote(it["price"])}{fastq}'">
          <div class="thumb" style="background:{_bg};color:{_col}"><span class="spec">{it["spec"]}</span>
            <svg width="90" height="56" viewBox="0 0 96 60" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{it["icon"]}</svg>
          </div>
          <h3>{it["name"]}</h3>{fastbadge}
          <div class="meta">{it["city"]} · {it["meta"]}</div>{att}
          <div class="rate"><span class="star">★★★★★</span> <b>{r}</b> · {it["orders"]} заказов</div>{deliv}{mint}
          <div class="line">
            <span class="badge"><span class="dot"></span> {it["status"]}</span>
            <span class="price-sm">{it["price"]}<span class="per">/ {it["unit"]}</span></span>
          </div>
        </article>'''

def svc_row(svc):
    sid, title, desc, ic, frm = svc
    cnt = len([i for i in items if sid in i["svc"]])
    names = ' '.join(i["name"] for i in items if sid in i["svc"])
    words = (title + ' ' + desc + ' ' + names).lower()
    if cnt % 10 == 1 and cnt % 100 != 11: word = "машина"
    elif cnt % 10 in (2,3,4) and cnt % 100 not in (12,13,14): word = "машины"
    else: word = "машин"
    return f'''      <a class="svc" href="usluga-{sid}.html" data-words="{words}">
        <span class="ic">{icon24(ic)}</span>
        <span class="txt"><h3>{title}</h3><p>{desc}</p></span>
        <span class="right"><span class="from">{frm}</span><span class="cnt">{cnt} {word}</span></span>
        <span class="arr">→</span>
      </a>'''

SUGGEST = []
for sid, title, desc, ic, frm in SERVICES:
    SUGGEST.append({"t": title, "k": "Услуга", "u": f"usluga-{sid}.html"})
for it in items:
    _fq = '&fast=1' if it.get("fast") else ''
    SUGGEST.append({"t": it["name"], "k": "Машина", "u": f"ispolnitel.html?m={quote(it['name'])}&p={quote(it['price'])}{_fq}"})

services_block = '''  <!-- MACHINES -->
  <section id="services">
    <div class="wrap">
      <div class="sec-head">
        <h2>Что нужно на объекте?</h2>
        <p>Выберите услугу — покажем свободные машины с ценами и датами. Всё с оператором, документы включены.</p>
      </div>
      <div class="search-wrap">
        <input class="svc-search" id="svcSearch" type="search" placeholder="Найти: песок, автовышка, бетон…" autocomplete="off">
        <div class="suggest" id="suggest"></div>
      </div>
      <script>window.TS_SUGGEST = __SUGGEST__;</script>
      <div id="svcList">
''' + "".join(
        '<div class="svc-group"><div class="svc-cap">' + cap + '</div><div class="svc-list">'
        + "".join(svc_row(x) for x in grp) + '</div></div>'
        for cap, grp in [
            ("Техника с экипажем", [x for x in SERVICES if x[0] != 'oborudovanie']),
            ("Оборудование", [x for x in SERVICES if x[0] == 'oborudovanie']),
        ]) + '''
      </div>
      <div class="svc-empty" id="svcEmpty">Ничего не нашли. Оставьте заявку — подберём вручную и скажем, есть ли такая техника.<br><a class="btn btn-primary" href="zapros.html" style="display:inline-block;margin-top:14px">Оставить заявку</a></div>
    </div>
  </section>

'''

MAP = '''      <div class="ymap-wrap">
        <iframe class="ymap" src="https://yandex.ru/map-widget/v1/?ll=37.6173%2C55.7558&z=11" loading="lazy" title="Карта свободных машин"></iframe>
        <div class="map-hint">Точное место машины — после подтверждения заказа</div>
      </div>'''

# ---------------------------------------------------------------- страница комплекта автопарка
packs_json = json.dumps([
    {"n": p[0], "c": p[1], "d": p[2], "p": p[3],
     "city": "Химки", "radius": "до 40 км", "term": "смена",
     "rating": "4,8", "orders": 64,
     "tel": "+7 (495) 120-45-67", "mail": "zakaz@avtopark.ru",
     "works": ["Вывоз грунта", "Разработка котлована", "Планировка участка"]}
    for p in PACKAGES], ensure_ascii=False)

pack_page = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Комплект техники — Такето</title>
<link rel="stylesheet" href="styles.css?v=105">
</head>
<body>
<header>
  <div class="wrap bar">
    <div class="logo"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
    <div class="spacer"></div>
    <a class="btn btn-ghost" href="usluga-avtopark.html">Все автопарки</a>
    <a class="btn btn-primary order-btn" href="zapros.html">Заказать</a>
  </div>
</header>

<main>
  <div class="wrap" style="padding-top:26px;max-width:760px">
    <div id="packHead"></div>
    <div id="packBody"></div>
  </div>
</main>

<script>
var PACKS = __PACKS__;
var idx = 0;
try {
  var q = new URLSearchParams(location.search).get('p');
  if (q !== null){ idx = Math.max(0, Math.min(PACKS.length - 1, Number(q) || 0)); }
} catch(e){}

var pk = PACKS[idx];

document.title = pk.n + ' — Такето';

document.getElementById('packHead').innerHTML =
  '<div class="lbl">Автопарк · ' + pk.city + ' · выезд ' + pk.radius + '</div>' +
  '<h1 style="font-size:26px;margin-top:8px">' + pk.n + '</h1>' +
  '<div class="meta" style="margin-top:6px">★ ' + pk.rating + ' · ' + pk.orders + ' заказов · цена за ' + pk.term + ' — ' + pk.p + '</div>';

document.getElementById('packBody').innerHTML =
  '<div class="pk-block"><h2>Что входит</h2><div class="pk-comp">' + pk.c + '</div></div>' +
  '<div class="pk-block"><h2>Что делаем</h2><div class="pv-works">' +
    pk.works.map(function(w){ return '<span class="pv-work">' + w + '</span>'; }).join('') +
  '</div></div>' +
  '<div class="pk-block"><h2>Условия</h2>' +
    '<div class="specs">' +
      '<div class="sp"><span>Цена</span><b>' + pk.p + ' за ' + pk.term + '</b></div>' +
      '<div class="sp"><span>Минимальный заказ</span><b>' + pk.term + '</b></div>' +
      '<div class="sp"><span>База</span><b>' + pk.city + '</b></div>' +
      '<div class="sp"><span>Радиус выезда</span><b>' + pk.radius + '</b></div>' +
    '</div>' +
  '</div>' +
  '<div class="pk-block"><h2>Контакты</h2>' +
    '<div class="pk-tel">' +
      '<a href="tel:+74951204567" class="pk-tel-link">' + pk.tel + '</a>' +
      '<div class="pk-mail">' + pk.mail + '</div>' +
      '<div class="pk-note">Диспетчер на связи с 8:00 до 20:00.</div>' +
    '</div>' +
    '<div class="pk-acts">' +
      '<a class="btn btn-primary" href="chat.html?pack=' + idx + '&name=' + encodeURIComponent(pk.n) + '&comp=' + encodeURIComponent(pk.c) + '">Заказать этот автопарк</a>' +
      '<a class="btn btn-ghost" href="chat.html">Написать в чат</a>' +
    '</div>' +
  '</div>';
</script>
<script src="phone.js?v=3"></script>
<script src="location.js?v=4"></script>
</body>
</html>
"""
pack_page = pack_page.replace('__PACKS__', packs_json)
open('avtopark-komplekt.html', 'w', encoding='utf-8').write(pack_page)

# ---------------------------------------------------------------- поиск оборудования
eq_items = [i for i in items if 'oborudovanie' in i['svc']]
def _dist(m):
    import re as _re
    m = _re.match(r"\s*([0-9]+(?:[,.][0-9]+)?)", m or "")
    return float(m.group(1).replace(",", ".")) if m else 50

eq_json = json.dumps([
    {"n": i["name"], "s": i["spec"], "p": i["price"], "u": i["unit"],
     "d": _dist(i["meta"]), "m": i["meta"], "city": i["city"]}
    for i in eq_items], ensure_ascii=False)

eq_page = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Оборудование — Такето</title>
<link rel="stylesheet" href="styles.css?v=105">
</head>
<body>
<header>
  <div class="wrap bar">
    <div class="logo"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
    <div class="spacer"></div>
    <a class="btn btn-ghost" href="index.html">На главную</a>
    <a class="btn btn-primary order-btn" href="zapros.html">Оставить заявку</a>
  </div>
</header>

<main class="auth-wrap">
  <div class="auth" style="max-width:720px">
    <h1>Что нужно из оборудования?</h1>
    <p class="sub">Начните вводить — покажем только подходящее. Если не нашли, оставьте заявку: подберём вручную.</p>

    <div class="eq-search">
      <input class="inp2" id="eqInput" type="search" placeholder="Генератор, бытовка, компрессор…" autocomplete="off">
    </div>

    <div class="eq-radius">
      <span>Показывать в радиусе</span>
      <select class="inp2" id="eqRadius" style="margin:0;width:auto">
        <option value="10">10 км</option>
        <option value="30">30 км</option>
        <option value="50">50 км</option>
        <option value="100" selected>100 км</option>
        <option value="200">200 км</option>
        <option value="300">300 км</option>
        <option value="500">500 км</option>
        <option value="99999">По всей РФ</option>
      </select>
    </div>

    <div class="eq-hints" id="eqHints"></div>
    <div id="eqResults" class="machines" style="margin-top:18px"></div>
    <div class="eq-empty" id="eqEmpty" hidden>Ничего не нашли. <a href="zapros.html">Оставьте заявку</a> — подберём и скажем цену.</div>
  </div>
</main>

<script>
var EQ = __EQ__;
var POP = ['Генератор', 'Бытовка', 'Контейнер', 'Компрессор', 'Биотуалет', 'Леса'];

var RADIUS = 100;

var inp = document.getElementById('eqInput');
var res = document.getElementById('eqResults');
var hints = document.getElementById('eqHints');
var empty = document.getElementById('eqEmpty');

function card(it){
  var url = 'ispolnitel.html?m=' + encodeURIComponent(it.n) + '&p=' + encodeURIComponent(it.p);
  return '<article class="card machine" data-url="' + url + '">'
    + '<div class="thumb"><span class="spec">' + it.s + '</span></div>'
    + '<div class="m-body"><h3>' + it.n + '</h3>'
    + '<div class="m-row"><span class="price">' + it.p + '</span><span class="m-unit">/ ' + it.u + '</span></div>'
    + '<div class="m-meta">' + it.m + '</div>'
    + '</div></article>';
}

function render(){
  var q = (inp.value || '').trim().toLowerCase().replace(/ё/g, 'е');
  if (!q){
    res.innerHTML = '';
    empty.hidden = true;
    hints.innerHTML = '<div class="eq-cap">Часто берут</div>' + POP.map(function(p){
      return '<button type="button" class="chip" data-pop="' + p + '">' + p + '</button>';
    }).join('');
    return;
  }
  hints.innerHTML = '';
  var hit = EQ.filter(function(it){
    return (it.n + ' ' + it.s).toLowerCase().replace(/ё/g, 'е').indexOf(q) !== -1;
  });
  hit = hit.filter(function(it){ return it.d <= RADIUS; });
  var CITY = '';
  try { CITY = localStorage.getItem('ts_city') || ''; } catch(e){}
  if (CITY) hit = hit.filter(function(it){ return it.city === CITY; });
  hit.sort(function(a, b){ return a.d - b.d; });
  res.innerHTML = hit.length
    ? '<div class="eq-cap">' + (RADIUS > 1000 ? 'По всей РФ · ближе к вам сверху' : 'Ближе всего · до ' + RADIUS + ' км') + '</div>' + hit.map(card).join('')
    : '';
  empty.hidden = hit.length > 0;
}

inp.addEventListener('input', render);
document.getElementById('eqRadius').addEventListener('change', function(){
  RADIUS = Number(this.value); render();
});

hints.addEventListener('click', function(e){
  var b = e.target.closest('[data-pop]');
  if (b){ inp.value = b.getAttribute('data-pop'); render(); }
});

res.addEventListener('click', function(e){
  var c = e.target.closest('[data-url]');
  if (c) location.href = c.getAttribute('data-url');
});

render();
</script>
<script src="phone.js?v=3"></script>
<script src="location.js?v=4"></script>
<script src="auth.js?v=2"></script>
</body>
</html>
"""
eq_page = eq_page.replace('__EQ__', eq_json)
open('oborudovanie.html', 'w', encoding='utf-8').write(eq_page)

# ---------------------------------------------------------------- «нужно сейчас»
fast_items = sorted([i for i in items if i.get("fast")], key=lambda x: x["meta"])
suggest_json = json.dumps(sorted(set(i["name"] for i in items)), ensure_ascii=False)

fast_json = json.dumps([
    {"n": i["name"], "s": i["spec"], "p": i["price"], "u": i["unit"], "m": i["meta"]}
    for i in fast_items], ensure_ascii=False)

srochno_page = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Нужно сейчас — Такето</title>
<link rel="stylesheet" href="styles.css?v=105">
</head>
<body>
<header>
  <div class="wrap bar">
    <div class="logo"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
    <div class="spacer"></div>
    <a class="btn btn-ghost" href="index.html">На главную</a>
  </div>
</header>

<main class="auth-wrap">
  <div class="auth" style="max-width:640px">

    <div id="sr1">
      <h1>Нужно сейчас</h1>
      <p class="sub">Короткий заказ на 1–3 часа. Ближайшая машина выезжает сразу — за смену платить не нужно.</p>

      <div class="field">
        <label for="srWhat">Что нужно</label>
        <div class="type-wrap">
          <input class="inp2" id="srWhat" type="text" style="margin-top:0" autocomplete="off">
          <div class="suggest" id="srSugg" style="display:none"></div>
        </div>
      </div>

      <div class="field">
        <label for="srAddr">Куда</label>
        <input class="inp2" id="srAddr" type="text" style="margin-top:0" autocomplete="off">

        <button type="button" class="map-open" id="srMapBtn" onclick="toggleSrMap()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a7 7 0 00-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>
          <span id="srMapBtnText">Указать на карте</span>
        </button>

        <div class="basemap" id="srMap" hidden style="height:200px;margin-top:10px;cursor:crosshair">
          <div class="bm-grid"></div>
          <div class="bm-pin" id="srPin" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:none">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a7 7 0 00-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>
          </div>
          <div class="bm-label" id="srMapLabel">нажмите, чтобы поставить точку</div>
        </div>
      </div>

      <div class="field">
        <label>На сколько</label>
        <div class="seg" id="srDur">
          <button type="button">1 час</button>
          <button type="button" class="on">2 часа</button>
          <button type="button">3 часа</button>
        </div>
      </div>

      <div class="field">
        <label for="srTel">Телефон</label>
        <input class="inp2" id="srTel" type="tel" style="margin-top:0">
      </div>

      <div id="srErr" hidden style="background:#fdecec;color:#b3261e;border-radius:10px;padding:10px 12px;font-size:13.5px;margin:14px 0"></div>
      <button class="btn btn-primary" onclick="srGo()">Найти машину сейчас</button>
      <div class="legal">Оплата — напрямую исполнителю после работы. Площадка денег не берёт.</div>
    </div>

    <div id="sr2" hidden>
      <h1>Ищем машину</h1>
      <p class="sub">Разослали ближайшим. Обычно отвечают за пару минут.</p>
      <div class="sr-timer"><span id="srClock">2:00</span> до ответа</div>
      <div id="srList"></div>
      <a class="back" onclick="srBack()">← Изменить заявку</a>
    </div>

    <div id="sr3" hidden>
      <h1>Машина едет</h1>
      <p class="sub">Исполнитель принял заявку. Созвонитесь и уточните подъезд.</p>
      <div class="card" style="padding:20px;margin:18px 0">
        <div style="font-size:17px;font-weight:800" id="srWho">—</div>
        <div style="font-size:13px;color:var(--muted);margin-top:4px" id="srWhen">—</div>
        <div style="font-size:13px;color:var(--muted);margin-top:2px" id="srAddrShown">—</div>
      </div>
      <a class="btn btn-primary" id="srCall" href="tel:+74950000000" style="display:block;text-align:center">Позвонить исполнителю</a>
      <a class="back" href="index.html" style="display:block;text-align:center;margin-top:14px">На главную</a>
    </div>

  </div>
</main>

<script>
var FAST = __FAST__;
var NAMES = __NAMES__;
var picked = null;

document.querySelectorAll('#srDur button').forEach(function(b){
  b.addEventListener('click', function(){
    document.querySelectorAll('#srDur button').forEach(function(x){ x.classList.remove('on'); });
    b.classList.add('on');
  });
});

(function(){
  var inp = document.getElementById('srWhat');
  var box = document.getElementById('srSugg');
  if (!inp || !box) return;

  function norm(x){ return (x || '').toLowerCase().replace(/ё/g, 'е'); }

  function render(){
    var q = norm(inp.value).trim();
    if (!q){ box.style.display = 'none'; return; }
    var hits = NAMES.filter(function(n){ return norm(n).indexOf(q) > -1; }).slice(0, 8);
    if (!hits.length){
      box.innerHTML = '<div class="sg-empty">Такого нет в каталоге — опишите словами, подберём вручную</div>';
      box.style.display = 'block';
      return;
    }
    box.innerHTML = hits.map(function(n){
      return '<button type="button" class="sg-item" data-v="' + n.replace(/"/g, '&quot;') + '">' + n + '</button>';
    }).join('');
    box.style.display = 'block';
  }

  inp.addEventListener('input', render);
  inp.addEventListener('focus', render);
  box.addEventListener('click', function(e){
    var b = e.target.closest('[data-v]');
    if (b){ inp.value = b.getAttribute('data-v'); box.style.display = 'none'; }
  });
  document.addEventListener('click', function(e){
    if (!box.contains(e.target) && e.target !== inp) box.style.display = 'none';
  });
})();

function toggleSrMap(){
  var m = document.getElementById('srMap');
  m.hidden = !m.hidden;
  if (!m.hidden) m.scrollIntoView({behavior:'smooth', block:'center'});
}

(function(){
  var m = document.getElementById('srMap');
  if (!m) return;
  m.addEventListener('click', function(e){
    var r = m.getBoundingClientRect();
    var pin = document.getElementById('srPin');
    pin.style.display = 'flex';
    pin.style.left = (e.clientX - r.left) + 'px';
    pin.style.top = (e.clientY - r.top) + 'px';
    document.getElementById('srMapLabel').textContent = 'точка указана';
    document.getElementById('srMapBtnText').textContent = 'Точка указана — изменить';
    document.getElementById('srMapBtn').classList.add('has-point');
    window.__srPoint = true;

    // подстановка адреса: демонстрационный список, пока нет геокодера
    var r2 = m.getBoundingClientRect();
    var px = (e.clientX - r2.left) / r2.width;
    var py = (e.clientY - r2.top) / r2.height;
    var ADDRS = [
      {x:0.18,y:0.22,a:'Химки, ул. Ленинградская, 12'},
      {x:0.42,y:0.18,a:'Москва, Ленинградский пр-т, 74'},
      {x:0.70,y:0.24,a:'Мытищи, ул. Мира, 5'},
      {x:0.25,y:0.55,a:'Москва, ул. Свободы, 35'},
      {x:0.55,y:0.50,a:'Москва, Волоколамское ш., 88'},
      {x:0.78,y:0.62,a:'Королёв, ул. Калинина, 6'},
      {x:0.35,y:0.80,a:'Одинцово, ул. Говорова, 20'},
      {x:0.68,y:0.82,a:'Реутов, ул. Победы, 3'}
    ];
    var best = ADDRS[0], bd = 9;
    ADDRS.forEach(function(pt){
      var d = Math.hypot(pt.x - px, pt.y - py);
      if (d < bd){ bd = d; best = pt; }
    });
    var f = document.getElementById('srAddr');
    if (f && !f.value.trim()) f.value = best.a;
  });
})();

function srGo(){
  var what = document.getElementById('srWhat').value.trim();
  var addr = document.getElementById('srAddr').value.trim();
  var tel = document.getElementById('srTel').value.trim();
  var err = document.getElementById('srErr');

  function fail(id, msg){
    err.textContent = msg; err.hidden = false;
    document.getElementById(id).focus();
  }

  if (!what) return fail('srWhat', 'Напишите, что нужно — самосвал, погрузчик, вышка.');
  if (!addr && !window.__srPoint) return fail('srAddr', 'Укажите адрес или поставьте точку на карте.');
  if ((tel || '').replace(/\\D/g, '').length < 11) return fail('srTel', 'Укажите телефон полностью.');

  err.hidden = true;
  document.getElementById('sr1').hidden = true;
  document.getElementById('sr2').hidden = false;
  renderList(what);
  startClock();
}

function renderList(what){
  var box = document.getElementById('srList');
  box.innerHTML = FAST.slice(0, 5).map(function(it, i){
    var state = i === 0 ? 'accepted' : (i < 3 ? 'wait' : 'busy');
    var label = state === 'accepted' ? 'Принял заявку' : (state === 'wait' ? 'Смотрит заявку' : 'Свободна позже');
    return '<div class="sr-item ' + state + '" data-i="' + i + '">'
      + '<div><b>' + it.n + '</b><div class="sr-sub">' + it.s + ' · ' + it.m + '</div></div>'
      + '<div class="sr-state">' + label + '</div></div>';
  }).join('');

  box.querySelectorAll('.sr-item').forEach(function(el){
    el.addEventListener('click', function(){
      var i = Number(el.getAttribute('data-i'));
      picked = FAST[i];
      showPick();
    });
  });
}

function showPick(){
  document.getElementById('sr2').hidden = true;
  document.getElementById('sr3').hidden = false;
  document.getElementById('srWho').textContent = picked.n + ' · ' + picked.s;
  var dur = document.querySelector('#srDur button.on');
  document.getElementById('srWhen').textContent = 'Работа: ' + (dur ? dur.textContent : '2 часа') + ' · цену скажет исполнитель';
  document.getElementById('srAddrShown').textContent = 'Адрес: ' + document.getElementById('srAddr').value.trim();
}

function srBack(){
  document.getElementById('sr2').hidden = true;
  document.getElementById('sr1').hidden = false;
}

var clockTimer = null;
function startClock(){
  var left = 120;
  var el = document.getElementById('srClock');
  clearInterval(clockTimer);
  clockTimer = setInterval(function(){
    left--;
    var m = Math.floor(left / 60), s2 = left % 60;
    if (el) el.textContent = m + ':' + (s2 < 10 ? '0' : '') + s2;
    if (left <= 0) clearInterval(clockTimer);
  }, 1000);
}
</script>
<script src="phone.js?v=3"></script>
<script src="location.js?v=4"></script>
</body>
</html>
"""
srochno_page = srochno_page.replace('__FAST__', fast_json)
srochno_page = srochno_page.replace('__NAMES__', suggest_json)
open('srochno.html', 'w', encoding='utf-8').write(srochno_page)

# ---------------------------------------------------------------- страницы услуг
HEAD = '''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — свободные машины и цены | Такето</title>
<meta name="description" content="{desc} Свободные машины с оператором по России, цены и даты.">
<link rel="stylesheet" href="styles.css?v=105">
</head>
<body>

<header>
  <div class="wrap bar">
    <div class="logo">
      <img src="logo-full.png" alt="Такето" class="logo-img">
    </div>
    <div class="spacer"></div>
    <button class="city-btn"><span data-city>Москва</span> <i>▾</i></button>
    <a class="phone" href="tel:+74950000000">+7 495 000-00-00</a>
    <a class="btn btn-ghost auth-out" href="vhod.html">Войти</a>
    <a class="btn btn-primary order-btn" href="index.html#form">Заказать</a>
  </div>
</header>
'''

FOOT = '''
<footer style="margin-top:50px">
  <div class="wrap foot">
    <div>
      <div class="logo" style="font-size:16px;margin-bottom:10px">
        <img src="logo-full.png" alt="Такето" class="logo-img">
      </div>
      <div>Работаем по всей России · ежедневно 8:00–22:00</div>
      <div style="margin-top:6px"><a href="tel:+74950000000">+7 495 000-00-00</a></div>
    </div>
    <div style="display:flex;gap:28px;flex-wrap:wrap">
      <a href="index.html">Все услуги</a>
      <a href="#">Оферта</a>
      <a href="#">Политика данных</a>
      <a href="#">Стать исполнителем</a>
    </div>
  </div>
</footer>
</body>
<script src="phone.js?v=3"></script>
<script src="location.js?v=4"></script>
<script src="citydata.js?v=2"></script>
<script src="cities.js?v=8"></script>
</html>
'''

for sid, title, desc, ic, frm in SERVICES:
    ms = [i for i in items if sid in i["svc"]]
    cards = "\n".join(card(i, sid) for i in ms)
    radius_row = """
      <div id="radiusRow" class="radius-row" hidden style="margin-bottom:20px">
        <span>Радиус поиска</span>
        <select id="radSel" class="inp2" style="margin-top:0;margin-left:8px;max-width:160px">
          <option value="50">50 км</option>
          <option value="100" selected>100 км</option>
          <option value="200">200 км</option>
          <option value="500">500 км</option>
          <option value="99999">Вся Россия</option>
        </select>
      </div>"""
    if sid == 'gruzoperevozki':
        city_switch = """
      <div class="seg" id="citySwitch" style="margin-bottom:20px;max-width:420px">
        <button class="on" data-mode="all">Все</button>
        <button data-mode="city">По городу</button>
        <button data-mode="intercity">Между городами</button>
      </div>""" + radius_row
    else:
        city_switch = radius_row
    if sid == 'avtopark':
        cards = "\n".join(
            f'''<article class="card pack" onclick="location.href='avtopark-komplekt.html?p={i}'" style="cursor:pointer">
          <div class="pack-h">{p[0]}</div>
          <div class="pack-comp">{p[1]}</div>
          <p class="pack-desc">{p[2]}</p>
          <div class="pack-foot"><span class="pack-price">{p[3]}</span><a class="btn btn-primary" href="chat.html?pack={i}&name={quote(p[0])}&comp={quote(p[1])}" onclick="event.stopPropagation()">Заказать автопарк</a></div>
        </article>''' for i, p in enumerate(PACKAGES))
        rows = "\n".join(
            f'          <tr><td>{p[0]}</td><td class="spec-cell">{p[1]}</td><td class="num">{p[3]}</td><td>смена</td></tr>'
            for p in PACKAGES)
    else:
        rows = "\n".join(
            f'          <tr data-name="{i["name"]}"><td>{i["name"]}</td><td class="spec-cell">{i["spec"]}</td><td class="num">{i["price"]}</td><td>{i["unit"]}</td></tr>'
            for i in ms)
    body = f'''
<main>
  <div class="wrap" style="padding-top:26px">
    <a href="index.html" style="font-size:13.5px;color:var(--muted);text-decoration:none">← Все услуги</a>
    <h1 style="margin-top:14px;font-size:clamp(26px,4vw,42px)">{title}</h1>
    <p class="lead" style="margin:12px 0 0">{desc}</p>
    <p class="note" style="margin-top:10px">Свободных машин: {len(ms)} · с оператором · документы включены</p>
  </div>

  <section style="padding-top:30px">
    <div class="wrap">
      <h2 style="margin-bottom:18px;font-size:20px">Свободные машины на карте</h2>
{MAP}      {city_switch}
      <div class="grid3" id="cardsBox">
{cards}
      </div>

      <script>
      (function(){{
        var box = document.getElementById('cardsBox');
        if (!box) return;

        var CITY = '';
        var RADIUS = 100;

        function readCity(){{
          try {{ return localStorage.getItem('ts_city') || ''; }} catch(e){{ return ''; }}
        }}

        function coordOf(name){{
          var list = window.CITIES || [];
          for (var i = 0; i < list.length; i++){{ if (list[i].n === name) return list[i]; }}
          return null;
        }}

        function km(a, b){{
          if (!a || !b) return 99999;
          var R = 6371, rad = Math.PI / 180;
          var dLat = (b.lat - a.lat) * rad, dLon = (b.lon - a.lon) * rad;
          var x = Math.sin(dLat/2)*Math.sin(dLat/2) + Math.cos(a.lat*rad)*Math.cos(b.lat*rad)*Math.sin(dLon/2)*Math.sin(dLon/2);
          return 2 * R * Math.atan2(Math.sqrt(x), Math.sqrt(1-x));
        }}

        var radSel = document.getElementById('radSel');
        if (radSel) radSel.addEventListener('change', function(){{ RADIUS = Number(this.value) || 100; apply(); }});

        var btns = document.querySelectorAll('#citySwitch button');
        var mode = 'all';

        function apply(){{
          CITY = readCity();
          var row = document.getElementById('radiusRow');
          if (row) row.hidden = !CITY;

          var shown = 0;
          box.querySelectorAll('.card.machine').forEach(function(c){{
            var m = c.getAttribute('data-mode');
            var cty = c.getAttribute('data-city');
            var okMode = (mode === 'all' || m === mode || m === 'both');
            var okCity = true;
            if (CITY) okCity = (RADIUS >= 99999) ? true : (km(coordOf(CITY), coordOf(cty)) <= RADIUS);
            var ok = okMode && okCity;
            c.style.display = ok ? '' : 'none';
            if (ok) shown++;
          }});

          document.querySelectorAll('table tbody tr').forEach(function(r){{
            var n = r.getAttribute('data-name');
            var c = n ? box.querySelector('.card[data-name="' + n + '"]') : null;
            if (c) r.style.display = (c.style.display === 'none') ? 'none' : '';
          }});

          var note = document.querySelector('.note');
          if (note){{
            var where = '';
            if (CITY) where = RADIUS >= 99999 ? (' · ' + CITY) : (' · до ' + RADIUS + ' км от ' + CITY);
            note.textContent = 'Свободных машин: ' + shown + where + ' · с оператором · документы включены';
          }}

          var msg = document.getElementById('svcNoCity');
          if (shown === 0){{
            if (!msg){{
              msg = document.createElement('div');
              msg.id = 'svcNoCity';
              msg.className = 'city-empty';
              msg.style.marginTop = '16px';
              msg.innerHTML = 'В этом городе пока нет машин. <a href="zapros.html">Оставьте заявку</a> — найдём под задачу.';
              box.parentNode.insertBefore(msg, box.nextSibling);
            }}
            msg.hidden = false;
            msg.innerHTML = CITY
              ? ('В городе ' + CITY + ' пока нет машин. <a href="zapros.html">Оставьте заявку</a> — подберём вручную. <a href="#" id="svcShowAll" style="margin-left:8px">Показать все города</a>')
              : 'Ничего не нашлось. <a href="zapros.html">Оставьте заявку</a> — подберём вручную.';
            var all = document.getElementById('svcShowAll');
            if (all) all.addEventListener('click', function(ev){{
              ev.preventDefault();
              try {{ localStorage.removeItem('ts_city'); }} catch(e){{}}
              location.reload();
            }});
          }} else if (msg){{
            msg.hidden = true;
          }}
        }}

        btns.forEach(function(b){{
          b.addEventListener('click', function(){{
            btns.forEach(function(x){{ x.classList.remove('on'); }});
            b.classList.add('on');
            mode = b.getAttribute('data-mode') || 'all';
            apply();
          }});
        }});

        apply();
        document.addEventListener('DOMContentLoaded', apply);
        window.addEventListener('load', apply);
      }})();
      </script>

      <div class="svc-empty" style="margin-top:26px;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap">
        <span>Не нашли подходящую машину на нужный день? Оставьте заявку — найдём под задачу и позвоним.</span>
        <a class="btn btn-primary" href="zapros.html">Оставить заявку</a>
      </div>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2>Цены</h2><p>Цену ставит исполнитель. На сайте показывается минимум по свободным машинам.</p></div>
      <table>
        <thead><tr><th>Машина</th><th>Размер / объём</th><th>Цена</th><th>За</th></tr></thead>
        <tbody>
{rows}
        </tbody>
      </table>
      <p class="note">Простой по вине заказчика свыше 30 минут — по часовой ставке.</p>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="wrap">
      <div class="form-wrap">
        <div>
          <h2>Не нашли нужное?</h2>
          <p>Оставьте заявку — подберём машину под задачу и скажем цену. Если нужного нет в списке, найдём через партнёров.</p>
        </div>
        <form onsubmit="event.preventDefault();this.querySelector('button').textContent='Заявка отправлена ✓';">
          <div><label for="tel">Телефон</label><input id="tel" type="tel" placeholder="+7 999 000-00-00" required></div>
          <div><label for="need">Что нужно</label><input id="need" type="text" placeholder="{title}"></div>
          <div><label for="addr">Адрес объекта</label><input id="addr" type="text" placeholder="Город, улица, дом"></div>
          <button class="btn btn-primary" type="submit">Узнать стоимость</button>
          <div class="fine">Оформить заказ можно без регистрации.<br>Нажимая, вы соглашаетесь с политикой обработки данных</div>
        </form>
      </div>
    </div>
  </section>
</main>
'''
    page = HEAD.format(title=title, desc=desc) + body + FOOT
    open(f'usluga-{sid}.html','w',encoding='utf-8').write(page)

# ---------------------------------------------------------------- поиск
def poisk_page():
    cards = "".join(card(i, '') for i in items)
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Поиск — Такето</title>
<meta name="description" content="Поиск техники и услуг на площадке.">
<link rel="icon" href="logo-h-armenian.png">
<link rel="stylesheet" href="styles.css?v=105">
</head>
<body>
<header>
  <div class="wrap bar">
    <div class="logo"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
    <div class="spacer"></div>
    <button class="city-btn"><span data-city>Москва</span> <i>▾</i></button>
    <a class="phone" href="tel:+74950000000">+7 495 000-00-00</a>
    <a class="btn btn-ghost auth-out" href="vhod.html">Войти</a>
    <a class="btn btn-primary" href="zapros.html">Заказать</a>
    <a class="btn btn-ghost auth-in" href="kabinet.html">Кабинет</a>
  </div>
</header>

<main>
  <div class="wrap" style="padding-top:26px">
    <h1 style="font-size:28px">Поиск</h1>
    <div class="hero-search" style="margin-top:16px">
      <input id="qInput" type="search" placeholder="Что нужно? Трал, вышка, генератор…" autocomplete="off" class="inp2" style="margin-top:0">
    </div>
    <div id="qInfo" class="meta" style="margin-top:12px"></div>
    <div class="machines" style="margin-top:16px" id="results">{cards}</div>
    <div id="qEmpty" class="city-empty" hidden style="margin-top:16px">
      Ничего не нашлось. <a href="zapros.html">Оставьте заявку</a> — подберём вручную.
    </div>
  </div>
</main>

<footer>
  <div class="wrap foot">
    <div>
      <div class="logo" style="font-size:16px;margin-bottom:10px"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
      <div>Работаем по всей России · ежедневно 8:00–22:00</div>
    </div>
    <div style="display:flex;gap:28px;flex-wrap:wrap">
      <a href="index.html">На главную</a>
      <a href="#">Оферта</a>
      <a href="#">Политика данных</a>
    </div>
  </div>
</footer>

<script src="phone.js?v=3"></script>
<script src="auth.js?v=2"></script>
<script src="location.js?v=4"></script>
<script src="citydata.js?v=2"></script>
<script src="cities.js?v=8"></script>
<script>
(function(){{
  var inp = document.getElementById('qInput');
  var cards = Array.prototype.slice.call(document.querySelectorAll('#results .card'));
  var info = document.getElementById('qInfo');
  var empty = document.getElementById('qEmpty');

  var CITY = '';
  try {{ CITY = localStorage.getItem('ts_city') || ''; }} catch(e){{}}

  function norm(x){{ return (x || '').toLowerCase().replace(/ё/g, 'е'); }}

  function apply(q){{
    q = norm((q || '').trim());
    inp.value = q;
    var shown = 0;
    cards.forEach(function(c){{
      var ok = (!q || norm(c.getAttribute('data-name')).indexOf(q) > -1)
            && (!CITY || c.getAttribute('data-city') === CITY);
      c.hidden = !ok;
      if (ok) shown++;
    }});
    var where = CITY ? ('в городе ' + CITY) : 'по всей России';
    info.textContent = q ? ('Найдено: ' + shown + ' ' + where + ' · запрос «' + inp.value + '»')
                         : ('Машины ' + where);
    empty.hidden = shown !== 0;
    document.title = q ? ('Поиск: ' + inp.value + ' — Такето') : 'Поиск — Такето';
  }}

  var start = '';
  try {{ start = new URLSearchParams(location.search).get('q') || ''; }} catch(e){{}}
  apply(start);

  inp.addEventListener('input', function(){{ apply(inp.value); }});
}})();
</script>
</body>
</html>
"""
    open('poisk.html', 'w', encoding='utf-8').write(html)

poisk_page()

# ---------------------------------------------------------------- городские страницы
CITIES = [("gorod.html","Казань"),("gorod-spb.html","Санкт-Петербург"),("gorod-ekb.html","Екатеринбург"),
          ("gorod-krd.html","Краснодар"),("gorod-nsk.html","Новосибирск"),("kazan.html","Казань")]

CITY_WHERE = {"Казань":"Казани","Санкт-Петербург":"Санкт-Петербурге",
              "Екатеринбург":"Екатеринбурге","Краснодар":"Краснодаре","Новосибирск":"Новосибирске"}

def city_page(fname, city):
    span = '<span data-city>' + city + '</span>'
    svc_rows = "".join(
        f'<a class="feat" href="usluga-{sid}.html" style="text-decoration:none">'
        f'<h3>{title}</h3><p>{desc}</p></a>'
        for sid, title, desc, ic, frm in SERVICES)
    cards = ''.join(card(i, '') for i in items)
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Техника с оператором — {city} — Такето</title>
<meta name="description" content="Заказать экскаватор, самосвал, вышку или кран. Цену называет владелец техники, вы выбираете по цене и рейтингу.">
<link rel="icon" href="logo-h-armenian.png">
<link rel="stylesheet" href="styles.css?v=105">
</head>
<body>
<header>
  <div class="wrap bar">
    <div class="logo"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
    <div class="spacer"></div>
    <button class="city-btn">{span} <i>▾</i></button>
    <a class="phone" href="tel:+74950000000">+7 495 000-00-00</a>
    <a class="btn btn-ghost auth-out" href="vhod.html">Войти</a>
    <a class="btn btn-primary order-btn" href="zapros.html">Заказать</a>
    <a class="btn btn-ghost auth-in" href="kabinet.html">Кабинет</a>
  </div>
</header>

<main>
  <div class="wrap hero">
    <div class="hero-grid">
      <div>
        <div class="eyebrow"><span class="dot"></span> {span} и область</div>
        <h1>Техника с оператором — {span}</h1>
        <p class="lead">Экскаваторы, самосвалы, вышки, краны, перевозки. Оператор включён, цену называет владелец техники — вы выбираете по цене и рейтингу.</p>
        <div class="cta">
          <a class="btn btn-primary" href="zapros.html">Оставить заявку</a>
          <a class="btn btn-ghost" href="#services">Смотреть технику</a>
        </div>
      </div>
      <div class="card preview">
        <div class="thumb"><span class="spec">кузов 20 м³</span></div>
        <h3 class="mt14">Самосвал 20 м³</h3>
        <p class="muted mt8" style="font-size:14px">Владелец из города {span}. Цена, свободные даты и рейтинг — в карточке.</p>
      </div>
    </div>
  </div>

  <section id="services">
    <div class="wrap">
      <div class="sec-head">
        <h2>Что можно заказать</h2>
        <p>Одиннадцать услуг. Цену называет владелец техники — вы видите предложения и выбираете.</p>
      </div>
      <div class="grid3">{svc_rows}</div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="sec-head">
        <h2>Свободные машины</h2>
        <p>Часть каталога. Всё остальное — на странице услуги.</p>
      </div>
      <div class="machines" style="margin-top:8px">{cards}</div>
      <p style="margin-top:20px"><a class="btn btn-ghost" href="index.html#services">Все услуги</a></p>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="wrap">
      <div class="form-wrap">
        <div>
          <h2>Не нашли нужное?</h2>
          <p>Опишите задачу — исполнители пришлют свои цены, вы выберете.</p>
        </div>
        <div>
          <a class="btn btn-primary" href="zapros.html" style="display:block;text-align:center">Оставить заявку</a>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap foot">
    <div>
      <div class="logo" style="font-size:16px;margin-bottom:10px"><img src="logo-full.png" alt="Такето" class="logo-img"></div>
      <div>{span} · ежедневно 8:00–22:00</div>
      <div style="margin-top:6px"><a href="tel:+74950000000">+7 495 000-00-00</a></div>
    </div>
    <div style="display:flex;gap:28px;flex-wrap:wrap">
      <a href="index.html">Москва</a>
      <a href="#">Оферта</a>
      <a href="#">Политика данных</a>
      <a href="dobavit.html">Стать исполнителем</a>
    </div>
  </div>
</footer>

<script src="phone.js?v=3"></script>
<script src="auth.js?v=2"></script>
<script src="location.js?v=4"></script>
<script src="cities.js?v=3"></script>
<script>
(function(){{
  var c = '';
  try {{ c = new URLSearchParams(location.search).get('c') || ''; }} catch(e){{}}
  if (!c) return;
  document.querySelectorAll('span[data-city]').forEach(function(el){{ el.textContent = c; }});
  var shown = 0;
  document.querySelectorAll('.machines .card').forEach(function(card){{
    var ok = card.getAttribute('data-city') === c;
    card.hidden = !ok;
    if (ok) shown++;
  }});
  var wrap = document.querySelector('.machines');
  if (wrap && shown === 0){{
    wrap.insertAdjacentHTML('afterend', '<div class="city-empty">В этом городе пока нет машин. Оставьте заявку — найдём технику и скажем, когда появится.</div>');
  }}
  document.title = 'Техника с оператором — ' + c + ' — Такето';
}})();
</script>
</body>
</html>
"""
    open(fname, 'w', encoding='utf-8').write(html)

for _f, _c in CITIES:
    city_page(_f, _c)
print("городских страниц:", len(CITIES))

# ---------------------------------------------------------------- index
html = open('index.html', encoding='utf-8').read()

def splice(start, end, new):
    global html
    if start not in html or end not in html:
        return
    a = html.index(start); b = html.index(end)
    html = html[:a] + new + html[b:]

splice("  <!-- MACHINES -->", "  <!-- INCLUDED -->", services_block)
splice("  <!-- SERVICES -->", "  <!-- INCLUDED -->", services_block)
splice("  <!-- PRICES -->", "  <!-- STEPS -->", "")
splice("  <!-- LINKS -->", "</main>", "")

SEARCH_JS = """
<script>
(function(){
  var inp = document.getElementById('svcSearch');
  if (!inp) return;
  var box = document.getElementById('suggest');
  var empty = document.getElementById('svcEmpty');
  var rows = Array.prototype.slice.call(document.querySelectorAll('.svc'));
  var data = window.TS_SUGGEST || [];
  var sel = -1;

  function esc(x){ return x.replace(/[&<>]/g, function(c){ return ({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]; }); }

  function render(q){
    var ql = q.trim().toLowerCase();
    if (!ql){ box.classList.remove('show'); box.innerHTML = ''; sel = -1; return; }
    var hits = data.filter(function(d){ return d.t.toLowerCase().indexOf(ql) !== -1; }).slice(0, 6);
    if (!hits.length){ box.classList.remove('show'); box.innerHTML = ''; return; }
    box.innerHTML = hits.map(function(d){
      var t = d.t, i = t.toLowerCase().indexOf(ql);
      var html = esc(t.slice(0, i)) + '<mark>' + esc(t.slice(i, i + ql.length)) + '</mark>' + esc(t.slice(i + ql.length));
      return '<a href="' + d.u + '"><span>' + html + '</span><span class="kind">' + d.k + '</span></a>';
    }).join('');
    box.classList.add('show');
    sel = -1;
  }

  function filterList(q){
    var ql = q.trim().toLowerCase(), shown = 0;
    rows.forEach(function(r){
      var hit = !ql || (r.dataset.words || '').indexOf(ql) !== -1;
      r.hidden = !hit; if (hit) shown++;
    });
    document.querySelectorAll('.svc-group').forEach(function(g){
      var any = Array.prototype.slice.call(g.querySelectorAll('.svc')).some(function(r){ return !r.hidden; });
      g.hidden = !any;
    });
    if (empty) empty.classList.toggle('show', shown === 0 && !!ql);
  }

  inp.addEventListener('input', function(){ render(inp.value); filterList(inp.value); });
  inp.addEventListener('focus', function(){ if (inp.value) render(inp.value); });
  inp.addEventListener('blur', function(){ setTimeout(function(){ box.classList.remove('show'); }, 160); });

  inp.addEventListener('keydown', function(e){
    var items = box.querySelectorAll('a');
    if (!items.length) return;
    if (e.key === 'ArrowDown'){ e.preventDefault(); sel = Math.min(sel + 1, items.length - 1); }
    else if (e.key === 'ArrowUp'){ e.preventDefault(); sel = Math.max(sel - 1, 0); }
    else if (e.key === 'Enter'){ if (sel >= 0){ e.preventDefault(); location.href = items[sel].href; } return; }
    else if (e.key === 'Escape'){ box.classList.remove('show'); return; }
    items.forEach(function(a, i){ a.classList.toggle('sel', i === sel); });
  });
})();
</script>
"""


HERO_JS = """
<script>
(function(){
  var inp = document.getElementById('heroSearch');
  var box = document.getElementById('heroSugg');
  if (!inp || !box) return;
  function data(){ return window.TS_SUGGEST || []; }
  function esc(x){ return x.replace(/[&<>]/g, function(c){ return ({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]; }); }
  function render(){
    var q = inp.value.trim().toLowerCase();
    if (!q){ box.classList.remove('show'); box.innerHTML = ''; return; }
    var hits = data().filter(function(d){ return d.t.toLowerCase().indexOf(q) !== -1; }).slice(0, 6);
    if (!hits.length){
      box.innerHTML = '<a href="zapros.html?what=' + encodeURIComponent(inp.value.trim()) + '">'
        + '<span>Оставить заявку — подберём вручную</span><span class="kind">Заявка</span></a>';
      box.classList.add('show');
      return;
    }
    box.innerHTML = hits.map(function(d){
      var t = d.t, i = t.toLowerCase().indexOf(q);
      var html = esc(t.slice(0, i)) + '<mark>' + esc(t.slice(i, i + q.length)) + '</mark>' + esc(t.slice(i + q.length));
      return '<a href="' + d.u + '"><span>' + html + '</span><span class="kind">' + d.k + '</span></a>';
    }).join('');
    box.classList.add('show');
  }
  inp.addEventListener('input', render);
  inp.addEventListener('keydown', function(e){
    if (e.key === 'Enter'){ e.preventDefault(); heroGo(); }
    if (e.key === 'Escape'){ box.classList.remove('show'); }
  });
  document.addEventListener('click', function(e){
    if (!box.contains(e.target) && e.target !== inp) box.classList.remove('show');
  });
})();
function heroGo(){
  var q = (document.getElementById('heroSearch').value || '').trim();
  if (!q) return;
  location.href = 'poisk.html?q=' + encodeURIComponent(q);
}
</script>
"""

html = re.sub(r"<script>(?:(?!</script>).)*?(?:svcSearch|function heroGo)(?:(?!</script>).)*?</script>\n?", "", html, flags=re.S)
if 'svcSearch' in html:
    html = html.replace('</body>', SEARCH_JS + HERO_JS + '</body>', 1)

services_block = services_block.replace('__SUGGEST__', json.dumps(SUGGEST, ensure_ascii=False))
html = html.replace('__SUGGEST__', json.dumps(SUGGEST, ensure_ascii=False))
def _plural(n, one, few, many):
    n = abs(n) % 100
    if 11 <= n <= 14: return many
    n = n % 10
    if n == 1: return one
    if 2 <= n <= 4: return few
    return many

html = html.replace('__MACHINES_COUNT__', str(len(items)))
html = html.replace('__SERVICES_COUNT__', str(len(SERVICES)))
html = html.replace(str(len(items)) + ' машин ·', str(len(items)) + ' ' + _plural(len(items), 'машина', 'машины', 'машин') + ' ·')
html = html.replace(str(len(SERVICES)) + ' услуг', str(len(SERVICES)) + ' ' + _plural(len(SERVICES), 'услуга', 'услуги', 'услуг'))
open('index.html','w',encoding='utf-8').write(html)
json.dump({"services":[{"id":s[0],"title":s[1],"desc":s[2]} for s in SERVICES],
           "machines":items}, open('services.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print("готово:", len(SERVICES), "услуг,", len(items), "машин")

# --- Яндекс.Метрика ---
import glob as _glob
METRIKA_ID = '115285260'
_metrika = f"""<!-- Yandex.Metrika counter -->
<script type="text/javascript">
   (function(m,e,t,r,i,k,a){{m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};
   m[i].l=1*new Date();
   for (var j = 0; j < document.scripts.length; j++) {{if (document.scripts[j].src === r) {{ return; }}}}
   k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)}})
   (window, document, "script", "https://mc.yandex.ru/metrika/tag.js", "ym");
   ym({METRIKA_ID}, "init", {{ ssr: true, webvisor: true, clickmap: true, ecommerce: "dataLayer", accurateTrackBounce: true, trackLinks: true }});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/{METRIKA_ID}" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->"""

for _f in _glob.glob('*.html'):
    if _f.startswith('single'):
        continue
    _d = open(_f, encoding='utf-8').read()
    if 'mc.yandex.ru/metrika' in _d:
        continue
    _d = _d.replace('</body>', _metrika + '\n</body>', 1)
    open(_f, 'w', encoding='utf-8').write(_d)
print("метрика:", METRIKA_ID)

# --- закрыть сайт от поисковиков, пока не готов к запуску ---
import glob as _glob
NOINDEX = True
_robots_tag = '<meta name="robots" content="noindex,nofollow">'
for _f in _glob.glob('*.html'):
    if _f.startswith('single'):
        continue
    _d = open(_f, encoding='utf-8').read()
    _d = re.sub(r'\n?<meta name="robots"[^>]*>', '', _d)
    if NOINDEX and '<head>' in _d:
        _d = _d.replace('<head>', '<head>\n' + _robots_tag, 1)
    open(_f, 'w', encoding='utf-8').write(_d)
open('robots.txt', 'w', encoding='utf-8').write(
    'User-agent: *\nDisallow: /\n' if NOINDEX else 'User-agent: *\nAllow: /\n')
print("noindex:", NOINDEX)
