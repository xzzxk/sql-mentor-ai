export type Lang = "ru" | "kk" | "en";
const dictionary: Record<string,[string,string]> = {
"Для демонстрационного входа используйте вымышленные данные и отдельный пароль.": ["Use fictional data and a separate password for demo sign-in.", "Демонстрациялық кіру үшін ойдан шығарылған деректер мен бөлек құпиясөзді пайдаланыңыз."],
"Демонстрационный вход": ["Demo sign-in", "Демонстрациялық кіру"],
"SQL MENTOR AI / 2.5": ["SQL MENTOR AI / 2.5", "SQL MENTOR AI / 2.5"],
"Учебная платформа · v2.5": ["Learning platform · v2.5", "Оқу платформасы · v2.5"],
"Вход с настоящей почтой": ["Sign in with a real email", "Нақты электрондық пошта арқылы кіру"],
"Почта обрабатывается Firebase. В Neon сохраняются учебный псевдоним, роль и результаты. Преподаватель видит учебную активность своей группы.": ["Firebase processes your email. Neon stores your learning alias, role and results. Teachers can see activity in their own groups.", "Электрондық поштаны Firebase өңдейді. Neon оқу бүркеншік атын, рөлді және нәтижелерді сақтайды. Оқытушы өз тобының оқу белсенділігін көреді."],
"Я ознакомился с правилами обработки данных": ["I have read the data handling information", "Деректерді өңдеу туралы ақпаратпен таныстым"],
"Войти через Google": ["Sign in with Google", "Google арқылы кіру"],
"Повторно отправить подтверждение": ["Resend verification email", "Растау хатын қайта жіберу"],
"Введите электронную почту": ["Enter your email", "Электрондық поштаңызды енгізіңіз"],
"Пароль должен содержать не менее 12 символов": ["Password must contain at least 12 characters", "Құпиясөз кемінде 12 таңбадан тұруы керек"],
"Если аккаунт существует, письмо для восстановления будет отправлено.": ["If the account exists, a reset email will be sent.", "Аккаунт бар болса, қалпына келтіру хаты жіберіледі."],
"Письмо отправлено. Подтвердите адрес и войдите снова.": ["Email sent. Verify your address and sign in again.", "Хат жіберілді. Мекенжайды растап, қайта кіріңіз."],
"Подтвердите электронную почту перед входом.": ["Verify your email before signing in.", "Кірмес бұрын электрондық поштаңызды растаңыз."],
"Не удалось завершить вход. Проверьте данные или повторите позже.": ["Sign-in failed. Check your details or try again later.", "Кіру сәтсіз аяқталды. Деректерді тексеріңіз немесе кейін қайталаңыз."],
"Не удалось завершить вход": ["Sign-in failed", "Кіру сәтсіз аяқталды"],
"Вход через Firebase отключён": ["Firebase sign-in is disabled", "Firebase арқылы кіру өшірулі"],
"Подтвердите ознакомление с правилами данных": ["Acknowledge the data handling information", "Деректер туралы ақпаратпен танысқаныңызды растаңыз"],
"Не удалось подтвердить вход Firebase": ["Firebase sign-in could not be verified", "Firebase арқылы кіруді растау мүмкін болмады"],
"Для этого аккаунта используйте восстановление через Firebase": ["Use Firebase recovery for this account", "Бұл аккаунт үшін Firebase арқылы қалпына келтіруді пайдаланыңыз"],

"Слишком много попыток. Повторите позже.": ["Too many attempts. Try again later.", "Әрекет саны тым көп. Кейінірек қайталаңыз."],
"Облачный анализ Qwen": ["Cloud Qwen analysis", "Qwen бұлттық талдауы"],
"Дневной лимит исчерпан.": ["Daily limit reached.", "Күндік лимит аяқталды."],
"Облачный ИИ недоступен. Используется диагностика.": ["Cloud AI unavailable. Using diagnostics.", "Бұлттық ЖИ қолжетімсіз. Диагностика қолданылуда."],
"Осталось облачных запросов сегодня:": ["Cloud requests remaining today:", "Бүгін қалған бұлттық сұраныстар:"],
"Использовать облачную Qwen": ["Use cloud Qwen", "Бұлттық Qwen қолдану"],
"Облачный ИИ настроен.": ["Cloud AI configured.", "Бұлттық ЖИ бапталған."],
"Использовать нейросеть Qwen": ["Use Qwen model", "Qwen моделін қолдану"],

  "Изменения сохранены": [
    "Changes saved",
    "Өзгерістер сақталды"
  ],
  "Панель администратора": [
    "Administrator dashboard",
    "Әкімші панелі"
  ],
  "Управление пользователями, группами и локальной моделью": [
    "Manage users, groups and the local model",
    "Пайдаланушыларды, топтарды және жергілікті модельді басқару"
  ],
  "Обновить данные": [
    "Refresh data",
    "Деректерді жаңарту"
  ],
  "Данные пока недоступны.": [
    "Data is not available yet.",
    "Деректер әзірге қолжетімсіз."
  ],
  "Пользователи": [
    "Users",
    "Пайдаланушылар"
  ],
  "Группы": [
    "Groups",
    "Топтар"
  ],
  "Попытки": [
    "Attempts",
    "Талпыныстар"
  ],
  "Оценки": [
    "Grades",
    "Бағалар"
  ],
  "Состояние системы": [
    "System status",
    "Жүйе күйі"
  ],
  "● Онлайн": [
    "● Online",
    "● Онлайн"
  ],
  "База данных": [
    "Database",
    "Дерекқор"
  ],
  "● Готова": [
    "● Ready",
    "● Дайын"
  ],
  "● Недоступна / загрузка": [
    "● Unavailable / loading",
    "● Қолжетімсіз / жүктелуде"
  ],
  "LLM разрешена:": [
    "LLM allowed:",
    "LLM рұқсаты:"
  ],
  "да": [
    "yes",
    "иә"
  ],
  "нет": [
    "no",
    "жоқ"
  ],
  "· переменная запуска:": [
    "· startup setting:",
    "· іске қосу параметрі:"
  ],
  "включена": [
    "enabled",
    "қосулы"
  ],
  "выключена": [
    "disabled",
    "өшірулі"
  ],
  "Отключить LLM в приложении": [
    "Disable LLM in the app",
    "Қолданбада LLM өшіру"
  ],
  "Разрешить LLM в приложении": [
    "Allow LLM in the app",
    "Қолданбада LLM қосуға рұқсат беру"
  ],
  "Учебные группы": [
    "Learning groups",
    "Оқу топтары"
  ],
  "Название группы": [
    "Group name",
    "Топ атауы"
  ],
  "Создать группу": [
    "Create group",
    "Топ құру"
  ],
  "Сброс пароля:": [
    "Reset password:",
    "Құпиясөзді қалпына келтіру:"
  ],
  "Поиск по имени или email": [
    "Search by name or email",
    "Аты немесе email бойынша іздеу"
  ],
  "Пользователь": [
    "User",
    "Пайдаланушы"
  ],
  "Роль": [
    "Role",
    "Рөл"
  ],
  "Группа": [
    "Group",
    "Топ"
  ],
  "Блокировка": [
    "Block",
    "Бұғаттау"
  ],
  "Действие": [
    "Action",
    "Әрекет"
  ],
  "Администратор": [
    "Administrator",
    "Әкімші"
  ],
  "Студент": [
    "Student",
    "Студент"
  ],
  "Преподаватель": [
    "Teacher",
    "Оқытушы"
  ],
  "Без группы": [
    "No group",
    "Топсыз"
  ],
  "Сохранить": [
    "Save",
    "Сақтау"
  ],
  "Сбросить пароль": [
    "Reset password",
    "Құпиясөзді қалпына келтіру"
  ],
  "Роль администратора назначается владельцем базы. Назначьте преподавателю и студентам одну группу. Преподаватель видит только свою группу; без группы список пуст.": [
    "The database owner assigns the administrator role. Assign the same group to the teacher and students. Teachers see only their own group; without a group the list is empty.",
    "Әкімші рөлін дерекқор иесі тағайындайды. Оқытушы мен студенттерді бір топқа бекітіңіз. Оқытушы тек өз тобын көреді; топсыз тізім бос болады."
  ],
  "Журнал действий": [
    "Activity log",
    "Әрекеттер журналы"
  ],
  "· администратор #": [
    "· administrator #",
    "· әкімші #"
  ],
  "Нет записей.": [
    "No records.",
    "Жазбалар жоқ."
  ],
  "Основы баз данных": [
    "Database basics",
    "Дерекқор негіздері"
  ],
  "Агрегатные функции": [
    "Aggregate functions",
    "Агрегаттық функциялар"
  ],
  "Подзапросы": [
    "Subqueries",
    "Ішкі сұраныстар"
  ],
  "Процедуры и функции": [
    "Procedures and functions",
    "Процедуралар мен функциялар"
  ],
  "Триггеры": [
    "Triggers",
    "Триггерлер"
  ],
  "Транзакции": [
    "Transactions",
    "Транзакциялар"
  ],
  "Индексы": [
    "Indexes",
    "Индекстер"
  ],
  "Понимание задания": [
    "Understanding the task",
    "Тапсырманы түсіну"
  ],
  "Логика SQL": [
    "SQL logic",
    "SQL логикасы"
  ],
  "Правильность": [
    "Correctness",
    "Дұрыстық"
  ],
  "Качество кода": [
    "Code quality",
    "Код сапасы"
  ],
  "Исправление ошибок": [
    "Error correction",
    "Қателерді түзету"
  ],
  "Обоснование": [
    "Justification",
    "Негіздеу"
  ],
  "Аналитика": [
    "Analytics",
    "Талдау"
  ],
  "Загрузка статистики…": [
    "Loading statistics…",
    "Статистика жүктелуде…"
  ],
  "Тема": [
    "Topic",
    "Тақырып"
  ],
  "Заданий": [
    "Tasks",
    "Тапсырмалар"
  ],
  "Решено": [
    "Solved ",
    "Шешілгені "
  ],
  "Верно": [
    "Correct",
    "Дұрыс"
  ],
  "Неверно": [
    "Incorrect",
    "Қате"
  ],
  "Ошибки": [
    "Errors",
    "Қателер"
  ],
  "Выполнено": [
    "Executed",
    "Орындалды"
  ],
  "Критерий": [
    "Criterion",
    "Критерий"
  ],
  "Средний балл": [
    "Average score",
    "Орташа балл"
  ],
  "Средняя оценка": [
    "Average grade",
    "Орташа баға"
  ],
  "Оценено работ": [
    "Graded submissions",
    "Бағаланған жұмыстар"
  ],
  "Аналитика студентов": [
    "Student analytics",
    "Студенттерді талдау"
  ],
  "Моя аналитика": [
    "My analytics",
    "Менің талдауым"
  ],
  "Сводка по студентам вашей группы": [
    "Summary of students in your group",
    "Тобыңыздағы студенттердің жиынтық нәтижесі"
  ],
  "Ваши результаты и следующие шаги": [
    "Your results and next steps",
    "Нәтижелеріңіз және келесі қадамдар"
  ],
  "· фактические данные приложения": [
    "· actual application data",
    "· қолданбаның нақты деректері"
  ],
  "Скачать аналитику CSV": [
    "Download analytics CSV",
    "Талдауды CSV түрінде жүктеу"
  ],
  "Всего попыток": [
    "Total attempts",
    "Барлық талпыныстар"
  ],
  "Верных проверок": [
    "Correct checks",
    "Дұрыс тексерулер"
  ],
  "Верных решений / все попытки": [
    "Correct solutions / all attempts",
    "Дұрыс шешімдер / барлық талпыныстар"
  ],
  "Активность за 30 дней": [
    "Activity over 30 days",
    "30 күндегі белсенділік"
  ],
  "Столбцы показывают дни с попытками. Бирюзовый — верные решения, фиолетовый — остальные попытки.": [
    "Bars show days with attempts. Teal indicates correct solutions; purple indicates other attempts.",
    "Бағандар талпыныс болған күндерді көрсетеді. Көгілдір түс — дұрыс шешімдер, күлгін түс — басқа талпыныстар."
  ],
  "попыток,": [
    "attempts,",
    "талпыныс,"
  ],
  "верно": [
    "correct",
    "дұрыс"
  ],
  "Нет попыток за этот период.": [
    "No attempts in this period.",
    "Бұл кезеңде талпыныстар жоқ."
  ],
  "Результаты по темам": [
    "Results by topic",
    "Тақырыптар бойынша нәтижелер"
  ],
  "пар студент–задание": [
    "student–task pairs",
    "студент–тапсырма жұбы"
  ],
  "Верно:": [
    "Correct:",
    "Дұрыс:"
  ],
  "· Неверно:": [
    "· Incorrect:",
    "· Қате:"
  ],
  "· Ошибки:": [
    "· Errors:",
    "· Қателер:"
  ],
  "Диагностический профиль": [
    "Diagnostic profile",
    "Диагностикалық бейін"
  ],
  "Нет оценки": [
    "Not graded",
    "Баға жоқ"
  ],
  "ПЕРСОНАЛЬНЫЙ МАРШРУТ": [
    "PERSONAL LEARNING PATH",
    "ЖЕКЕ ОҚУ БАҒЫТЫ"
  ],
  "Рекомендации по результатам": [
    "Recommendations based on results",
    "Нәтижелер бойынша ұсыныстар"
  ],
  "Повторите тему «": [
    "Review the topic «",
    "Мына тақырыпты қайталаңыз «"
  ],
  "»: зафиксированы неверные решения или ошибки.": [
    "»: incorrect solutions or errors were recorded.",
    "»: қате шешімдер немесе қателер тіркелген."
  ],
  "Начните с первого практического задания.": [
    "Start with the first practical task.",
    "Бірінші практикалық тапсырмадан бастаңыз."
  ],
  "Ошибок и неверных проверок по доступным заданиям не зафиксировано.": [
    "No errors or incorrect checks have been recorded for available tasks.",
    "Қолжетімді тапсырмаларда қателер немесе қате тексерулер тіркелмеген."
  ],
  "Уделите внимание критерию «": [
    "Focus on the criterion «",
    "Мына критерийге назар аударыңыз «"
  ],
  "» (среднее": [
    "» (average",
    "» (орташа"
  ],
  "Следующая тема с незавершёнными заданиями:": [
    "Next topic with unfinished tasks:",
    "Аяқталмаған тапсырмалары бар келесі тақырып:"
  ],
  "Рекомендации рассчитаны по правилам, не являются оценкой LLM.": [
    "Recommendations are rule-based, not LLM grades.",
    "Ұсыныстар ережелерге негізделген, LLM бағасы емес."
  ],
  "Перейти к практике": [
    "Go to practice",
    "Практикаға өту"
  ],
  "Предварительный анализ локальной LLM": [
    "Preliminary local LLM analysis",
    "Жергілікті LLM алдын ала талдауы"
  ],
  "Предварительный анализ Gemini (архив)": [
    "Preliminary Gemini analysis (archive)",
    "Gemini алдын ала талдауы (мұрағат)"
  ],
  "Локальная диагностика (без LLM)": [
    "Local diagnostics (without LLM)",
    "Жергілікті диагностика (LLM жоқ)"
  ],
  "Недостаточно данных": [
    "Insufficient data",
    "Деректер жеткіліксіз"
  ],
  "Не является итоговой оценкой.": [
    "Not a final grade.",
    "Бұл қорытынды баға емес."
  ],
  "Ошибка": [
    "Error",
    "Қате"
  ],
  "SQL-помощник": [
    "SQL assistant",
    "SQL көмекшісі"
  ],
  "Получите подсказку и проверку запроса. Окончательную оценку выставляет преподаватель.": [
    "Get a hint and query analysis. The teacher assigns the final grade.",
    "Кеңес пен сұраныс талдауын алыңыз. Қорытынды бағаны оқытушы қояды."
  ],
  "Задание": [
    "Task",
    "Тапсырма"
  ],
  "Ваш SQL": [
    "Your SQL",
    "Сіздің SQL кодыңыз"
  ],
  "Использовать локальную нейросеть Qwen (SQL и условие задания)": [
    "Use local Qwen model (SQL and task description)",
    "Жергілікті Qwen моделін пайдалану (SQL және тапсырма шарты)"
  ],
  "Не вводите личные данные, пароли и ключи.": [
    "Do not enter personal data, passwords or keys.",
    "Жеке деректерді, құпиясөздерді және кілттерді енгізбеңіз."
  ],
  "Локальная LLM включена.": [
    "Local LLM is enabled.",
    "Жергілікті LLM қосулы."
  ],
  "LLM не включена; доступна локальная диагностика.": [
    "LLM is disabled; local diagnostics are available.",
    "LLM өшірулі; жергілікті диагностика қолжетімді."
  ],
  "Анализ…": [
    "Analyzing…",
    "Талдау жүріп жатыр…"
  ],
  "Получить подсказку": [
    "Get a hint",
    "Кеңес алу"
  ],
  "История подсказок": [
    "Hint history",
    "Кеңестер тарихы"
  ],
  "· Задание": [
    "· Task",
    "· Тапсырма"
  ],
  "Новые пароли не совпадают": [
    "New passwords do not match",
    "Жаңа құпиясөздер сәйкес келмейді"
  ],
  "После сброса все активные сеансы этого аккаунта будут завершены.": [
    "After resetting, all active sessions for this account will end.",
    "Қалпына келтіргеннен кейін осы аккаунттың барлық белсенді сеанстары аяқталады."
  ],
  "Ваш текущий пароль": [
    "Your current password",
    "Ағымдағы құпиясөзіңіз"
  ],
  "Новый пароль": [
    "New password",
    "Жаңа құпиясөз"
  ],
  "Повторите новый пароль": [
    "Repeat new password",
    "Жаңа құпиясөзді қайталаңыз"
  ],
  "Сохранить пароль": [
    "Save password",
    "Құпиясөзді сақтау"
  ],
  "Отмена": [
    "Cancel",
    "Бас тарту"
  ],
  ": сохранение события вставки…": [
    ": saving paste event…",
    ": қою оқиғасы сақталуда…"
  ],
  ": событие вставки сохранено.": [
    ": paste event saved.",
    ": қою оқиғасы сақталды."
  ],
  ": не удалось сохранить событие вставки —": [
    ": could not save paste event —",
    ": қою оқиғасын сақтау мүмкін болмады —"
  ],
  "ошибка запроса": [
    "request error",
    "сұраныс қатесі"
  ],
  "ПРАКТИКА / SQL": [
    "PRACTICE / SQL",
    "ПРАКТИКА / SQL"
  ],
  "SQL-тренажёр": [
    "SQL trainer",
    "SQL жаттықтырғышы"
  ],
  "из": [
    "of",
    "/"
  ],
  "Задания 19–31: отдельная учебная среда; в веб-демо 26–28 — проверка синтаксиса MySQL без выполнения.": [
    "Tasks 19–31: separate learning environment; in the web demo, 26–28 check MySQL syntax without execution.",
    "19–31 тапсырмалар: бөлек оқу ортасы; веб-демода 26–28 тапсырмалар MySQL синтаксисін орындамай тексереді."
  ],
  "В веб-демо доступны 18 заданий SELECT; остальные — в локальной версии.": [
    "The web demo offers 18 SELECT tasks; the rest are in the local version.",
    "Веб-демода 18 SELECT тапсырмасы бар; қалғандары жергілікті нұсқада."
  ],
  "Задания": [
    "Tasks",
    "Тапсырмалар"
  ],
  "Все темы": [
    "All topics",
    "Барлық тақырыптар"
  ],
  "Основы": [
    "Basics",
    "Негіздер"
  ],
  "Агрегаты": [
    "Aggregates",
    "Агрегаттар"
  ],
  "Уровень": [
    "Level",
    "Деңгей"
  ],
  "Все уровни": [
    "All levels",
    "Барлық деңгейлер"
  ],
  "Нет заданий по фильтру.": [
    "No tasks match the filter.",
    "Сүзгіге сәйкес тапсырма жоқ."
  ],
  "Режим: проверка синтаксиса MySQL по учебному шаблону, без выполнения.": [
    "Mode: MySQL syntax check against a learning template, without execution.",
    "Режим: MySQL синтаксисін оқу үлгісімен орындамай тексеру."
  ],
  "Режим: изолированная SQLite, состояние сбрасывается перед запуском.": [
    "Mode: isolated SQLite; state resets before execution.",
    "Режим: оқшауланған SQLite; іске қосу алдында күй қалпына келтіріледі."
  ],
  "из 4": [
    "of 4",
    "/ 4"
  ],
  "Скрыть подсказку": [
    "Hide hint",
    "Кеңесті жасыру"
  ],
  "Подсказка": [
    "Hint",
    "Кеңес"
  ],
  "Структура учебных таблиц": [
    "Learning table structure",
    "Оқу кестелерінің құрылымы"
  ],
  "Исходные строки: (1,Ayan,85), (2,Dana,70), (3,Aliya,60). scratch(id INT).": [
    "Initial rows: (1,Ayan,85), (2,Dana,70), (3,Aliya,60). scratch(id INT).",
    "Бастапқы жолдар: (1,Ayan,85), (2,Dana,70), (3,Aliya,60). scratch(id INT)."
  ],
  "В учебном редакторе фиксируется факт вставки SQL (без содержимого буфера). Преподаватель своей группы видит эти события и обращения к помощнику. Это не доказательство списывания.": [
    "The learning editor records SQL paste events (not clipboard contents). Your group's teacher sees these events and assistant requests. This is not proof of cheating.",
    "Оқу редакторында SQL кодын қою фактісі тіркеледі (алмасу буферінің мазмұны сақталмайды). Тобыңыздың оқытушысы осы оқиғаларды және көмекшіге жүгінуді көреді. Бұл көшірудің дәлелі емес."
  ],
  "Сбросить редактор": [
    "Reset editor",
    "Редакторды қалпына келтіру"
  ],
  "Выполнить": [
    "Run",
    "Орындау"
  ],
  "Проверить решение": [
    "Check solution",
    "Шешімді тексеру"
  ],
  "Строк:": [
    "Rows:",
    "Жолдар:"
  ],
  "Цифровой след: последние 30 попыток": [
    "Digital trail: last 30 attempts",
    "Цифрлық із: соңғы 30 талпыныс"
  ],
  "Попыток пока нет.": [
    "No attempts yet.",
    "Талпыныстар әзірге жоқ."
  ],
  "Логика SQL-запроса": [
    "SQL query logic",
    "SQL сұранысының логикасы"
  ],
  "Функциональная правильность": [
    "Functional correctness",
    "Функционалдық дұрыстық"
  ],
  "Качество SQL-кода": [
    "SQL code quality",
    "SQL кодының сапасы"
  ],
  "Обоснование решения": [
    "Solution justification",
    "Шешімді негіздеу"
  ],
  "Оценка предыдущей версии (без разбивки).": [
    "Grade from an earlier version (no breakdown).",
    "Алдыңғы нұсқадағы баға (бөлініссіз)."
  ],
  "Оценка сохранена": [
    "Grade saved",
    "Баға сақталды"
  ],
  "УПРАВЛЕНИЕ ОБУЧЕНИЕМ": [
    "LEARNING MANAGEMENT",
    "ОҚУДЫ БАСҚАРУ"
  ],
  "Кабинет преподавателя": [
    "Teacher dashboard",
    "Оқытушы кабинеті"
  ],
  "Студенты, цифровой след и оценивание по шести критериям.": [
    "Students, digital trail and assessment by six criteria.",
    "Студенттер, цифрлық із және алты критерий бойынша бағалау."
  ],
  "Студенты (": [
    "Students (",
    "Студенттер ("
  ],
  "Имя": [
    "Name",
    "Аты"
  ],
  "Открыть": [
    "Open",
    "Ашу"
  ],
  "Учебная активность": [
    "Learning activity",
    "Оқу белсенділігі"
  ],
  "Последние 100 событий. Вставка кода и обращение к помощнику не являются доказательством списывания. События вставки передаются браузером и могут быть неполными.": [
    "Last 100 events. Pasting code and using the assistant are not proof of cheating. Paste events are reported by the browser and may be incomplete.",
    "Соңғы 100 оқиға. Кодты қою және көмекшіге жүгіну көшірудің дәлелі емес. Қою оқиғаларын браузер жібереді және олар толық болмауы мүмкін."
  ],
  "Нет зарегистрированных событий.": [
    "No recorded events.",
    "Тіркелген оқиғалар жоқ."
  ],
  "Вставка в SQL-редактор (сообщение браузера)": [
    "Paste in SQL editor (browser report)",
    "SQL редакторына қою (браузер хабарламасы)"
  ],
  "Обращение к встроенному SQL-помощнику": [
    "Request to built-in SQL assistant",
    "Кіріктірілген SQL көмекшісіне жүгіну"
  ],
  "Попытки:": [
    "Attempts:",
    "Талпыныстар:"
  ],
  "Нет загруженных попыток.": [
    "No attempts loaded.",
    "Жүктелген талпыныстар жоқ."
  ],
  "Оценка:": [
    "Grade:",
    "Баға:"
  ],
  "Критерии оценивания": [
    "Assessment criteria",
    "Бағалау критерийлері"
  ],
  "Использовать локальную нейросеть Qwen": [
    "Use local Qwen model",
    "Жергілікті Qwen моделін пайдалану"
  ],
  "Не отправляйте запросы с персональными данными или секретами.": [
    "Do not submit queries with personal data or secrets.",
    "Жеке деректер немесе құпиялар бар сұраныстарды жібермеңіз."
  ],
  "Предварительный анализ": [
    "Preliminary analysis",
    "Алдын ала талдау"
  ],
  "Перенести предложенные баллы": [
    "Apply suggested scores",
    "Ұсынылған балдарды қолдану"
  ],
  "Оцените каждый критерий по доступным доказательствам. Если объяснения нет, запросите его у студента. Отсутствие ошибок само по себе не снижает балл.": [
    "Assess each criterion based on available evidence. If an explanation is missing, ask the student. Absence of errors alone does not reduce the score.",
    "Әр критерийді қолда бар дәлелдер негізінде бағалаңыз. Түсіндірме болмаса, студенттен сұраңыз. Қателердің болмауы өздігінен балды төмендетпейді."
  ],
  "(вес": [
    "(weight",
    "(салмағы"
  ],
  "Итог:": [
    "Total:",
    "Қорытынды:"
  ],
  "Подтверждаю оценку по всем критериям": [
    "I confirm the assessment for all criteria",
    "Барлық критерий бойынша бағалауды растаймын"
  ],
  "Комментарий": [
    "Comment",
    "Пікір"
  ],
  "Оценить": [
    "Grade",
    "Бағалау"
  ],
  "Оценки преподавателя": [
    "Teacher grades",
    "Оқытушы бағалары"
  ],
  "Загрузка…": [
    "Loading…",
    "Жүктелуде…"
  ],
  "Оценок пока нет.": [
    "No grades yet.",
    "Бағалар әзірге жоқ."
  ],
  "Сервер недоступен или вернул неожиданный ответ": [
    "Server unavailable or returned an unexpected response",
    "Сервер қолжетімсіз немесе күтпеген жауап қайтарды"
  ],
  "Проверьте введённые данные": [
    "Check the entered data",
    "Енгізілген деректерді тексеріңіз"
  ],
  "Аккаунт создан. Теперь войдите.": [
    "Account created. Please sign in.",
    "Аккаунт құрылды. Енді кіріңіз."
  ],
  "Ошибка соединения": [
    "Connection error",
    "Байланыс қатесі"
  ],
  "Не удалось завершить сессию на сервере.": [
    "Could not end the server session.",
    "Сервердегі сеансты аяқтау мүмкін болмады."
  ],
  "Учебная платформа · v2.0": [
    "Learning platform · v2.3",
    "Оқу платформасы · v2.3"
  ],
  "Выйти": [
    "Sign out",
    "Шығу"
  ],
  "Веб-демо: используйте вымышленные данные и отдельный пароль. Не используйте реальные персональные данные.": [
    "Web demo: use fictional data and a separate password. Do not use real personal data.",
    "Веб-демо: ойдан шығарылған деректер мен бөлек құпиясөзді пайдаланыңыз. Нақты жеке деректерді қолданбаңыз."
  ],
  "БАЗЫ ДАННЫХ / SQL": [
    "DATABASES / SQL",
    "ДЕРЕКҚОРЛАР / SQL"
  ],
  "Изучайте SQL": [
    "Learn SQL",
    "SQL тілін үйреніңіз"
  ],
  "шаг за шагом.": [
    "step by step.",
    "қадам сайын."
  ],
  "Интеллектуальная система обучения и контроля знаний.": [
    "Intelligent learning and knowledge assessment system.",
    "Оқыту және білімді бақылаудың зияткерлік жүйесі."
  ],
  "Регистрация": [
    "Registration",
    "Тіркелу"
  ],
  "Вход в систему": [
    "Sign in",
    "Жүйеге кіру"
  ],
  "Пароль": [
    "Password",
    "Құпиясөз"
  ],
  "Создать аккаунт": [
    "Create account",
    "Аккаунт құру"
  ],
  "Войти": [
    "Sign in",
    "Кіру"
  ],
  "Уже есть аккаунт": [
    "Already have an account",
    "Аккаунтым бар"
  ],
  "Забыли пароль?": [
    "Forgot password?",
    "Құпиясөзді ұмыттыңыз ба?"
  ],
  "Обратитесь к администратору для сброса пароля. Если потерян доступ к аккаунту администратора, владелец базы может запустить локальную утилиту recover_admin.py.": [
    "Contact the administrator to reset your password. If the administrator account is inaccessible, the database owner can run the local recover_admin.py utility.",
    "Құпиясөзді қалпына келтіру үшін әкімшіге жүгініңіз. Әкімші аккаунтына қол жеткізу жоғалса, дерекқор иесі жергілікті recover_admin.py құралын іске қоса алады."
  ],
  "Личный кабинет": [
    "Personal dashboard",
    "Жеке кабинет"
  ],
  "⚙ Администрирование": [
    "⚙ Administration",
    "⚙ Әкімшілендіру"
  ],
  "⌂ Главная": [
    "⌂ Home",
    "⌂ Басты бет"
  ],
  "▤ Мои оценки": [
    "▤ My grades",
    "▤ Менің бағаларым"
  ],
  "▦ Курс SQL": [
    "▦ SQL course",
    "▦ SQL курсы"
  ],
  "⌘ Практика SQL": [
    "⌘ SQL practice",
    "⌘ SQL практикасы"
  ],
  "↗ Мой прогресс": [
    "↗ My progress",
    "↗ Менің үлгерімім"
  ],
  "✦ SQL-помощник": [
    "✦ SQL assistant",
    "✦ SQL көмекшісі"
  ],
  "▥ Аналитика": [
    "▥ Analytics",
    "▥ Талдау"
  ],
  "⚿ Сменить пароль": [
    "⚿ Change password",
    "⚿ Құпиясөзді өзгерту"
  ],
  "Добро пожаловать,": [
    "Welcome,",
    "Қош келдіңіз,"
  ],
  "Ваш персональный маршрут изучения SQL": [
    "Your personal SQL learning path",
    "SQL тілін үйренудің жеке бағыты"
  ],
  "От первого запроса до сложных задач": [
    "From your first query to complex tasks",
    "Алғашқы сұраныстан күрделі тапсырмаларға дейін"
  ],
  "12 тем · 4 уровня сложности · SQL-помощник": [
    "12 topics · 4 difficulty levels · SQL assistant",
    "12 тақырып · 4 күрделілік деңгейі · SQL көмекшісі"
  ],
  "Начать обучение": [
    "Start learning",
    "Оқуды бастау"
  ],
  "Открыть тренажёр": [
    "Open trainer",
    "Жаттықтырғышты ашу"
  ],
  "Прогресс": [
    "Progress",
    "Үлгерім"
  ],
  "Диагностика": [
    "Diagnostics",
    "Диагностика"
  ],
  "Результаты": [
    "Results",
    "Нәтижелер"
  ],
  "Смена пароля": [
    "Change password",
    "Құпиясөзді өзгерту"
  ],
  "Пароль изменён. Войдите снова.": [
    "Password changed. Sign in again.",
    "Құпиясөз өзгертілді. Қайта кіріңіз."
  ],
  "← Все темы": [
    "← All topics",
    "← Барлық тақырыптар"
  ],
  "ТЕМА": [
    "TOPIC",
    "ТАҚЫРЫП"
  ],
  "Теория": [
    "Theory",
    "Теория"
  ],
  "Пример SQL": [
    "SQL example",
    "SQL мысалы"
  ],
  "Вопрос для самопроверки": [
    "Self-check question",
    "Өзін-өзі тексеру сұрағы"
  ],
  "Практические задания": [
    "Practical tasks",
    "Практикалық тапсырмалар"
  ],
  "ЛИЧНЫЙ КАБИНЕТ": [
    "PERSONAL DASHBOARD",
    "ЖЕКЕ КАБИНЕТ"
  ],
  "Мой прогресс": [
    "My progress",
    "Менің үлгерімім"
  ],
  "заданий": [
    "tasks",
    "тапсырма"
  ],
  "Загрузка прогресса…": [
    "Loading progress…",
    "Үлгерім жүктелуде…"
  ],
  "Практика пока недоступна": [
    "Practice is not available yet",
    "Практика әзірге қолжетімсіз"
  ],
  "Теоретический урок": [
    "Theory lesson",
    "Теориялық сабақ"
  ],
  "Открыть урок": [
    "Open lesson",
    "Сабақты ашу"
  ],
  "SQL MENTOR AI / 2.0": [
    "SQL MENTOR AI / 2.2",
    "SQL MENTOR AI / 2.2"
  ],
  "PLATFORM CONTROL / 08": [
    "PLATFORM CONTROL",
    "ПЛАТФОРМАНЫ БАСҚАРУ"
  ],
  "LEARNING INTELLIGENCE / 08": [
    "LEARNING INTELLIGENCE",
    "ОҚУ ТАЛДАУЫ"
  ],
  "Email": [
    "Email",
    "Электрондық пошта"
  ],
  "correct": [
    "Correct",
    "Дұрыс"
  ],
  "incorrect": [
    "Incorrect",
    "Қате"
  ],
  "executed": [
    "Executed",
    "Орындалды"
  ],
  "error": [
    "Error",
    "Қате"
  ],
  "Запрос выполнен": [
    "Query executed",
    "Сұраныс орындалды"
  ],
  "Решение верное!": [
    "Correct solution!",
    "Шешім дұрыс!"
  ],
  "Результат отличается от ожидаемого": [
    "Result differs from expected",
    "Нәтиже күтілгеннен өзгеше"
  ],
  "Синтаксис проверен (без выполнения MySQL)": [
    "Syntax checked (without MySQL execution)",
    "Синтаксис тексерілді (MySQL орындалмады)"
  ],
  "Синтаксис верный! Выполнение MySQL не проверялось.": [
    "Correct syntax! MySQL execution was not tested.",
    "Синтаксис дұрыс! MySQL орындалуы тексерілмеді."
  ],
  "Для демо используйте вымышленный адрес вида student@example.invalid": [
    "For the demo, use a fictional address such as student@example.invalid",
    "Демо үшін student@example.invalid сияқты ойдан шығарылған мекенжайды қолданыңыз"
  ],
  "Email уже зарегистрирован": [
    "Email is already registered",
    "Электрондық пошта тіркелген"
  ],
  "Неверный email или пароль": [
    "Incorrect email or password",
    "Электрондық пошта немесе құпиясөз қате"
  ],
  "Аккаунт заблокирован": [
    "Account blocked",
    "Аккаунт бұғатталған"
  ],
  "Войдите в аккаунт": [
    "Sign in to your account",
    "Аккаунтыңызға кіріңіз"
  ],
  "Сессия истекла": [
    "Session expired",
    "Сеанс мерзімі аяқталды"
  ],
  "Задание не найдено": [
    "Task not found",
    "Тапсырма табылмады"
  ],
  "Требуется роль студента": [
    "Student role required",
    "Студент рөлі қажет"
  ],
  "Требуется роль преподавателя": [
    "Teacher role required",
    "Оқытушы рөлі қажет"
  ],
  "Требуется роль администратора": [
    "Administrator role required",
    "Әкімші рөлі қажет"
  ],
  "Слишком много событий": [
    "Too many events",
    "Оқиғалар тым көп"
  ],
  "Студент не найден": [
    "Student not found",
    "Студент табылмады"
  ],
  "Баллы должны быть от 0 до 100": [
    "Scores must be from 0 to 100",
    "Балдар 0 мен 100 аралығында болуы керек"
  ],
  "Введите комментарий": [
    "Enter a comment",
    "Пікір енгізіңіз"
  ],
  "Попытка не найдена": [
    "Attempt not found",
    "Талпыныс табылмады"
  ],
  "Локальная LLM отключена администратором": [
    "Local LLM disabled by administrator",
    "Жергілікті LLM әкімші тарапынан өшірілген"
  ],
  "Введите название группы": [
    "Enter group name",
    "Топ атауын енгізіңіз"
  ],
  "Группа уже существует": [
    "Group already exists",
    "Топ бұрыннан бар"
  ],
  "Недопустимая роль": [
    "Invalid role",
    "Жарамсыз рөл"
  ],
  "Нельзя изменять собственный аккаунт": [
    "Cannot modify your own account",
    "Өз аккаунтыңызды өзгертуге болмайды"
  ],
  "Пользователь не найден": [
    "User not found",
    "Пайдаланушы табылмады"
  ],
  "Назначение администраторов выполняется владельцем базы данных": [
    "Administrators are assigned by the database owner",
    "Әкімшілерді дерекқор иесі тағайындайды"
  ],
  "Группа не найдена": [
    "Group not found",
    "Топ табылмады"
  ],
  "Неверный текущий пароль": [
    "Incorrect current password",
    "Ағымдағы құпиясөз қате"
  ],
  "Используйте смену собственного пароля": [
    "Use the change password form",
    "Құпиясөзді өзгерту нысанын қолданыңыз"
  ],
  "Сброс администратора выполняет владелец БД": [
    "The database owner resets administrator passwords",
    "Әкімші құпиясөзін дерекқор иесі қалпына келтіреді"
  ],
  "Только запросы SELECT": [
    "Only SELECT queries",
    "Тек SELECT сұраныстары"
  ],
  "Не более 100 строк": [
    "At most 100 rows",
    "100 жолдан артық емес"
  ],
  "Проверка": [
    "Check",
    "Тексеру"
  ],
  "Результат": [
    "Result",
    "Нәтиже"
  ],
  "Синтаксис MySQL": [
    "MySQL syntax",
    "MySQL синтаксисі"
  ],
  "Соответствует учебному шаблону; не выполнялся": [
    "Matches the learning template; not executed",
    "Оқу үлгісіне сәйкес; орындалмаған"
  ],
  "Синтаксис соответствует шаблону MySQL; выполнение не проверялось.": [
    "Syntax matches the MySQL template; execution was not tested.",
    "Синтаксис MySQL үлгісіне сәйкес; орындалуы тексерілмеді."
  ],
  "Проверка состояния учебной базы пройдена.": [
    "Learning database state check passed.",
    "Оқу дерекқорының күйін тексеру сәтті өтті."
  ],
  "Оба набора тестов пройдены.": [
    "Both test sets passed.",
    "Екі тест жиынтығы да сәтті өтті."
  ],
  "Результат отличается от ожидаемого.": [
    "Result differs from expected.",
    "Нәтиже күтілгеннен өзгеше."
  ],
  "Запрос не прошёл проверку. Проверьте синтаксис и структуру таблиц.": [
    "Query did not pass. Check syntax and table structure.",
    "Сұраныс тексеруден өтпеді. Синтаксис пен кесте құрылымын тексеріңіз."
  ],
  "Остальные критерии требуют проверки преподавателем.": [
    "Other criteria require teacher review.",
    "Қалған критерийлерді оқытушы тексеруі керек."
  ],
  "Все студенты": [
    "All students",
    "Барлық студенттер"
  ],
  "Выведите id, name, score всех студентов.": [
    "Return id, name and score for all students.",
    "Барлық студенттердің id, name және score өрістерін шығарыңыз."
  ],
  "Укажите три столбца после SELECT.": [
    "List three columns after SELECT.",
    "SELECT-тен кейін үш бағанды көрсетіңіз."
  ],
  "Фильтрация": [
    "Filtering",
    "Сүзгілеу"
  ],
  "Выведите name и score студентов с баллом строго больше 80.": [
    "Return name and score for students scoring strictly above 80.",
    "Балы 80-нен жоғары студенттердің name және score өрістерін шығарыңыз."
  ],
  "WHERE score > 80.": [
    "WHERE score > 80.",
    "WHERE score > 80."
  ],
  "Сортировка": [
    "Sorting",
    "Сұрыптау"
  ],
  "Выведите name и score всех студентов по убыванию балла.": [
    "Return name and score of all students in descending score order.",
    "Барлық студенттердің name және score өрістерін балдың кему ретімен шығарыңыз."
  ],
  "ORDER BY score DESC.": [
    "ORDER BY score DESC.",
    "ORDER BY score DESC."
  ],
  "Выведите количество студентов одним числом.": [
    "Return the number of students as one number.",
    "Студенттер санын бір сан түрінде шығарыңыз."
  ],
  "COUNT(*).": [
    "COUNT(*).",
    "COUNT(*)."
  ],
  "JOIN": [
    "JOIN",
    "JOIN"
  ],
  "Выведите имя каждого студента и название его группы (name, title).": [
    "Return each student's name and group title (name, title).",
    "Әр студенттің аты мен тобының атауын (name, title) шығарыңыз."
  ],
  "Свяжите group_id с id группы.": [
    "Join group_id to the group id.",
    "group_id өрісін топтың id өрісімен байланыстырыңыз."
  ],
  "Подзапрос": [
    "Subquery",
    "Ішкі сұраныс"
  ],
  "Выведите name и score студентов с баллом выше среднего.": [
    "Return name and score for students scoring above the average.",
    "Балы орташа мәннен жоғары студенттердің name және score өрістерін шығарыңыз."
  ],
  "Вычислите AVG во вложенном SELECT.": [
    "Calculate AVG in a nested SELECT.",
    "AVG мәнін ішкі SELECT арқылы есептеңіз."
  ],
  "Уникальные группы": [
    "Unique groups",
    "Бірегей топтар"
  ],
  "Выведите уникальные group_id студентов.": [
    "Return distinct student group_id values.",
    "Студенттердің бірегей group_id мәндерін шығарыңыз."
  ],
  "Используйте DISTINCT.": [
    "Use DISTINCT.",
    "DISTINCT қолданыңыз."
  ],
  "Диапазон баллов": [
    "Score range",
    "Балл аралығы"
  ],
  "Выведите name, score для баллов от 70 до 90 включительно.": [
    "Return name and score for scores between 70 and 90 inclusive.",
    "Балы 70 пен 90 аралығындағы (шеттерін қоса) студенттердің name және score өрістерін шығарыңыз."
  ],
  "Используйте BETWEEN.": [
    "Use BETWEEN.",
    "BETWEEN қолданыңыз."
  ],
  "Выведите средний балл всех студентов.": [
    "Return the average score of all students.",
    "Барлық студенттердің орташа балын шығарыңыз."
  ],
  "Используйте AVG.": [
    "Use AVG.",
    "AVG қолданыңыз."
  ],
  "Число студентов по группам": [
    "Student count by group",
    "Топтар бойынша студент саны"
  ],
  "Выведите group_id и число студентов каждой группы.": [
    "Return group_id and the number of students in each group.",
    "group_id және әр топтағы студент санын шығарыңыз."
  ],
  "GROUP BY и COUNT.": [
    "GROUP BY and COUNT.",
    "GROUP BY және COUNT."
  ],
  "Группы и средний балл": [
    "Groups and average score",
    "Топтар және орташа балл"
  ],
  "Выведите title и средний балл каждой группы.": [
    "Return title and average score for each group.",
    "Әр топтың title өрісі мен орташа балын шығарыңыз."
  ],
  "Соедините таблицы, затем сгруппируйте.": [
    "Join the tables, then group.",
    "Кестелерді біріктіріп, содан кейін топтастырыңыз."
  ],
  "Максимум группы": [
    "Group maximum",
    "Топтағы ең жоғары балл"
  ],
  "Выведите name, score студентов, имеющих максимальный балл в своей группе (включая равные максимумы).": [
    "Return name and score for students with the maximum score in their group, including ties.",
    "Өз тобында ең жоғары балл алған студенттердің name және score өрістерін (тең балдарды қоса) шығарыңыз."
  ],
  "Используйте коррелированный подзапрос.": [
    "Use a correlated subquery.",
    "Корреляциялық ішкі сұранысты қолданыңыз."
  ],
  "Ключи студентов": [
    "Student keys",
    "Студент кілттері"
  ],
  "Выведите id и group_id всех студентов.": [
    "Return id and group_id for all students.",
    "Барлық студенттердің id және group_id өрістерін шығарыңыз."
  ],
  "Выберите два поля.": [
    "Select two fields.",
    "Екі өрісті таңдаңыз."
  ],
  "Группы с высоким средним": [
    "Groups with high averages",
    "Орташа балы жоғары топтар"
  ],
  "Выведите group_id и средний балл групп со средним баллом выше 75.": [
    "Return group_id and average score for groups with an average above 75.",
    "Орташа балы 75-тен жоғары топтардың group_id өрісі мен орташа балын шығарыңыз."
  ],
  "HAVING фильтрует группы.": [
    "HAVING filters groups.",
    "HAVING топтарды сүзеді."
  ],
  "Студенты выше среднего своей группы": [
    "Students above their group average",
    "Өз тобының орташа балынан жоғары студенттер"
  ],
  "Выведите name, score студентов с баллом строго выше среднего своей группы.": [
    "Return name and score for students scoring strictly above their own group average.",
    "Балы өз тобының орташа балынан жоғары студенттердің name және score өрістерін шығарыңыз."
  ],
  "Сравните с AVG по той же группе.": [
    "Compare with AVG for the same group.",
    "Сол топтың AVG мәнімен салыстырыңыз."
  ],
  "Названия групп": [
    "Group titles",
    "Топ атаулары"
  ],
  "Выведите id и title всех групп.": [
    "Return id and title of all groups.",
    "Барлық топтардың id және title өрістерін шығарыңыз."
  ],
  "Таблица groups.": [
    "Table groups.",
    "groups кестесі."
  ],
  "Сумма баллов": [
    "Total score",
    "Балдар қосындысы"
  ],
  "Выведите сумму всех баллов.": [
    "Return the sum of all scores.",
    "Барлық балдардың қосындысын шығарыңыз."
  ],
  "SUM(score).": [
    "SUM(score).",
    "SUM(score)."
  ],
  "Группы без потери строк": [
    "Groups without losing rows",
    "Жолдарды жоғалтпай топтарды шығару"
  ],
  "Выведите title и число студентов каждой группы, включая пустые группы.": [
    "Return title and student count for every group, including empty groups.",
    "Бос топтарды қоса, әр топтың title өрісі мен студент санын шығарыңыз."
  ],
  "LEFT JOIN и COUNT по id студента.": [
    "LEFT JOIN and COUNT on student id.",
    "LEFT JOIN және студент id бойынша COUNT."
  ],
  "Создание таблицы": [
    "Create table",
    "Кесте құру"
  ],
  "Создайте courses(id INT PRIMARY KEY, title VARCHAR(100)).": [
    "Create courses(id INT PRIMARY KEY, title VARCHAR(100)).",
    "courses(id INT PRIMARY KEY, title VARCHAR(100)) кестесін құрыңыз."
  ],
  "CREATE TABLE и PRIMARY KEY.": [
    "CREATE TABLE and PRIMARY KEY.",
    "CREATE TABLE және PRIMARY KEY."
  ],
  "Добавление столбца": [
    "Add column",
    "Баған қосу"
  ],
  "Добавьте столбец email VARCHAR(100) в lab_students.": [
    "Add email VARCHAR(100) to lab_students.",
    "lab_students кестесіне email VARCHAR(100) бағанын қосыңыз."
  ],
  "ALTER TABLE ... ADD COLUMN.": [
    "ALTER TABLE ... ADD COLUMN.",
    "ALTER TABLE ... ADD COLUMN."
  ],
  "Удаление таблицы": [
    "Drop table",
    "Кестені жою"
  ],
  "Удалите учебную таблицу scratch.": [
    "Drop the learning table scratch.",
    "scratch оқу кестесін жойыңыз."
  ],
  "DROP TABLE.": [
    "DROP TABLE.",
    "DROP TABLE."
  ],
  "Добавление записи": [
    "Insert record",
    "Жазба қосу"
  ],
  "Добавьте студента id=4, name=Alex, score=90 в lab_students.": [
    "Insert a student with id=4, name=Alex, score=90 into lab_students.",
    "lab_students кестесіне id=4, name=Alex, score=90 студентін қосыңыз."
  ],
  "INSERT INTO ... VALUES.": [
    "INSERT INTO ... VALUES.",
    "INSERT INTO ... VALUES."
  ],
  "Обновление записи": [
    "Update record",
    "Жазбаны жаңарту"
  ],
  "Измените балл студента id=2 на 95.": [
    "Change the score of student id=2 to 95.",
    "id=2 студентінің балын 95-ке өзгертіңіз."
  ],
  "UPDATE, SET и WHERE.": [
    "UPDATE, SET and WHERE.",
    "UPDATE, SET және WHERE."
  ],
  "Удаление записи": [
    "Delete record",
    "Жазбаны жою"
  ],
  "Удалите студента с id=3.": [
    "Delete the student with id=3.",
    "id=3 студентін жойыңыз."
  ],
  "DELETE FROM и WHERE.": [
    "DELETE FROM and WHERE.",
    "DELETE FROM және WHERE."
  ],
  "Представление": [
    "View",
    "Көрініс"
  ],
  "Создайте VIEW high_scores с полями id, name, score и условием score >= 80.": [
    "Create VIEW high_scores with id, name, score and condition score >= 80.",
    "id, name, score өрістері және score >= 80 шарты бар high_scores VIEW құрыңыз."
  ],
  "CREATE VIEW ... AS SELECT.": [
    "CREATE VIEW ... AS SELECT.",
    "CREATE VIEW ... AS SELECT."
  ],
  "Процедура": [
    "Procedure",
    "Процедура"
  ],
  "Создайте процедуру list_students() без параметров, возвращающую id, name, score из lab_students.": [
    "Create parameterless procedure list_students() returning id, name, score from lab_students.",
    "lab_students кестесінен id, name, score қайтаратын параметрсіз list_students() процедурасын құрыңыз."
  ],
  "CREATE PROCEDURE, затем один SELECT без BEGIN/END.": [
    "CREATE PROCEDURE followed by one SELECT without BEGIN/END.",
    "CREATE PROCEDURE, кейін BEGIN/END жоқ бір SELECT."
  ],
  "Функция": [
    "Function",
    "Функция"
  ],
  "Создайте детерминированную функцию double_score(x INT), возвращающую INT со значением x*2. Укажите NO SQL.": [
    "Create deterministic function double_score(x INT) returning INT x*2. Specify NO SQL.",
    "INT түріндегі x*2 мәнін қайтаратын детерминдік double_score(x INT) функциясын құрыңыз. NO SQL көрсетіңіз."
  ],
  "RETURNS INT, DETERMINISTIC, NO SQL, RETURN.": [
    "RETURNS INT, DETERMINISTIC, NO SQL, RETURN.",
    "RETURNS INT, DETERMINISTIC, NO SQL, RETURN."
  ],
  "Триггер": [
    "Trigger",
    "Триггер"
  ],
  "Создайте BEFORE INSERT триггер default_score на lab_students: FOR EACH ROW SET NEW.score=COALESCE(NEW.score,0).": [
    "Create BEFORE INSERT trigger default_score on lab_students: FOR EACH ROW SET NEW.score=COALESCE(NEW.score,0).",
    "lab_students кестесінде BEFORE INSERT default_score триггерін құрыңыз: FOR EACH ROW SET NEW.score=COALESCE(NEW.score,0)."
  ],
  "CREATE TRIGGER ... BEFORE INSERT ... FOR EACH ROW.": [
    "CREATE TRIGGER ... BEFORE INSERT ... FOR EACH ROW.",
    "CREATE TRIGGER ... BEFORE INSERT ... FOR EACH ROW."
  ],
  "Откат транзакции": [
    "Roll back transaction",
    "Транзакцияны кері қайтару"
  ],
  "Начните транзакцию, измените score на 100 у id=1 и отмените изменение (три команды).": [
    "Start a transaction, change score to 100 for id=1, then roll back (three commands).",
    "Транзакцияны бастап, id=1 үшін score мәнін 100-ге өзгертіп, өзгерісті кері қайтарыңыз (үш команда)."
  ],
  "START TRANSACTION, UPDATE, ROLLBACK.": [
    "START TRANSACTION, UPDATE, ROLLBACK.",
    "START TRANSACTION, UPDATE, ROLLBACK."
  ],
  "Индекс": [
    "Index",
    "Индекс"
  ],
  "Создайте индекс idx_score по столбцу score таблицы lab_students.": [
    "Create index idx_score on the score column of lab_students.",
    "lab_students кестесінің score бағанына idx_score индексін құрыңыз."
  ],
  "CREATE INDEX ... ON ... .": [
    "CREATE INDEX ... ON ... .",
    "CREATE INDEX ... ON ... ."
  ],
  "Фиксация транзакции": [
    "Commit transaction",
    "Транзакцияны бекіту"
  ],
  "Начните транзакцию, измените score на 100 у id=1 и зафиксируйте изменение (три команды).": [
    "Start a transaction, change score to 100 for id=1, then commit (three commands).",
    "Транзакцияны бастап, id=1 үшін score мәнін 100-ге өзгертіп, өзгерісті бекітіңіз (үш команда)."
  ],
  "START TRANSACTION, UPDATE, COMMIT.": [
    "START TRANSACTION, UPDATE, COMMIT.",
    "START TRANSACTION, UPDATE, COMMIT."
  ],
  "Реляционная база хранит данные в таблицах. Строка представляет объект, столбец — свойство. PRIMARY KEY уникально идентифицирует строку; FOREIGN KEY связывает таблицы. Связь один-ко-многим позволяет одной группе содержать много студентов.": [
    "A relational database stores data in tables. A row represents an object; a column represents a property. PRIMARY KEY uniquely identifies a row; FOREIGN KEY connects tables. A one-to-many relationship allows one group to contain many students.",
    "Реляциялық дерекқор деректерді кестелерде сақтайды. Жол нысанды, баған қасиетті білдіреді. PRIMARY KEY жолды бірегей анықтайды; FOREIGN KEY кестелерді байланыстырады. Бірден көпке байланысы бір топта бірнеше студент болуына мүмкіндік береді."
  ],
  "Определите первичный и внешний ключ таблицы students.": [
    "Identify the primary and foreign keys of students.",
    "students кестесінің бастапқы және сыртқы кілттерін анықтаңыз."
  ],
  "DDL изменяет структуру базы. CREATE TABLE создаёт таблицу, ALTER TABLE изменяет её, DROP TABLE удаляет таблицу вместе с данными. В MySQL многие DDL-команды вызывают неявный COMMIT.": [
    "DDL changes database structure. CREATE TABLE creates a table, ALTER TABLE changes it, DROP TABLE removes it with its data. In MySQL many DDL commands cause an implicit COMMIT.",
    "DDL дерекқор құрылымын өзгертеді. CREATE TABLE кесте құрады, ALTER TABLE оны өзгертеді, DROP TABLE кестені деректерімен бірге жояды. MySQL-де көптеген DDL командалары жасырын COMMIT орындайды."
  ],
  "Какая команда добавляет столбец?": [
    "Which command adds a column?",
    "Қай команда баған қосады?"
  ],
  "INSERT добавляет строки, UPDATE изменяет, DELETE удаляет. WHERE ограничивает изменяемые строки. Без WHERE UPDATE и DELETE затрагивают всю таблицу.": [
    "INSERT adds rows, UPDATE changes them, DELETE removes them. WHERE limits affected rows. Without WHERE, UPDATE and DELETE affect the entire table.",
    "INSERT жолдарды қосады, UPDATE өзгертеді, DELETE жояды. WHERE өзгертілетін жолдарды шектейді. WHERE болмаса, UPDATE және DELETE бүкіл кестеге әсер етеді."
  ],
  "Зачем нужен WHERE в UPDATE?": [
    "Why is WHERE needed in UPDATE?",
    "UPDATE командасында WHERE не үшін қажет?"
  ],
  "SELECT выбирает столбцы, FROM определяет таблицу, WHERE фильтрует строки, DISTINCT удаляет дубликаты, ORDER BY сортирует. DESC означает убывание.": [
    "SELECT chooses columns, FROM specifies the table, WHERE filters rows, DISTINCT removes duplicates, ORDER BY sorts. DESC means descending order.",
    "SELECT бағандарды таңдайды, FROM кестені көрсетеді, WHERE жолдарды сүзеді, DISTINCT қайталанатын мәндерді алып тастайды, ORDER BY сұрыптайды. DESC кему ретін білдіреді."
  ],
  "Чем WHERE отличается от ORDER BY?": [
    "How does WHERE differ from ORDER BY?",
    "WHERE мен ORDER BY айырмашылығы қандай?"
  ],
  "COUNT считает строки, AVG вычисляет среднее, SUM сумму, MIN и MAX крайние значения. GROUP BY объединяет строки по признаку. HAVING фильтрует уже сформированные группы. COUNT(column) не считает NULL.": [
    "COUNT counts rows, AVG calculates the average, SUM the sum, MIN and MAX extreme values. GROUP BY groups rows by a characteristic. HAVING filters formed groups. COUNT(column) does not count NULL.",
    "COUNT жолдарды санайды, AVG орташа мәнді, SUM қосындыны, MIN және MAX шеткі мәндерді есептейді. GROUP BY жолдарды белгісі бойынша топтайды. HAVING құрылған топтарды сүзеді. COUNT(column) NULL мәндерін санамайды."
  ],
  "Когда нужен HAVING вместо WHERE?": [
    "When is HAVING needed instead of WHERE?",
    "WHERE орнына HAVING қашан қажет?"
  ],
  "INNER JOIN оставляет совпадающие строки. LEFT JOIN сохраняет все строки слева, даже если совпадения справа нет. RIGHT JOIN сохраняет правую таблицу. Условие ON определяет связь.": [
    "INNER JOIN keeps matching rows. LEFT JOIN keeps every left row even without a match on the right. RIGHT JOIN preserves the right table. ON specifies the relationship.",
    "INNER JOIN сәйкес жолдарды қалдырады. LEFT JOIN оң жақта сәйкестік болмаса да сол жақтағы барлық жолды сақтайды. RIGHT JOIN оң жақ кестені сақтайды. ON байланыс шартын анықтайды."
  ],
  "Как сохранить группы без студентов?": [
    "How can groups without students be preserved?",
    "Студенттері жоқ топтарды қалай сақтауға болады?"
  ],
  "Подзапрос — SELECT внутри другого запроса. Скалярный подзапрос возвращает одно значение; IN проверяет принадлежность множеству. Коррелированный подзапрос использует данные внешней строки.": [
    "A subquery is a SELECT inside another query. A scalar subquery returns one value; IN checks membership in a set. A correlated subquery uses values from the outer row.",
    "Ішкі сұраныс — басқа сұраныстың ішіндегі SELECT. Скалярлық ішкі сұраныс бір мән қайтарады; IN жиынға тиістілікті тексереді. Корреляциялық ішкі сұраныс сыртқы жолдың деректерін пайдаланады."
  ],
  "Почему AVG можно вычислить во вложенном запросе?": [
    "Why can AVG be calculated in a subquery?",
    "AVG мәнін ішкі сұраныста неге есептеуге болады?"
  ],
  "Представление — именованный запрос, доступный как виртуальная таблица. Оно упрощает повторное использование запросов. Обычное VIEW не хранит отдельную копию результата.": [
    "A view is a named query available as a virtual table. It simplifies query reuse. An ordinary VIEW does not store a separate copy of its result.",
    "Көрініс — виртуалды кесте ретінде қолжетімді атаулы сұраныс. Ол сұраныстарды қайта пайдалануды жеңілдетеді. Қарапайым VIEW нәтиженің бөлек көшірмесін сақтамайды."
  ],
  "Чем VIEW отличается от обычной таблицы?": [
    "How does a VIEW differ from an ordinary table?",
    "VIEW қарапайым кестеден қалай ерекшеленеді?"
  ],
  "Хранимая процедура выполняется через CALL и может иметь параметры. Хранимая функция возвращает значение и может использоваться в выражении. Пример относится к MySQL.": [
    "A stored procedure is executed using CALL and may take parameters. A stored function returns a value and can be used in an expression. This example uses MySQL.",
    "Сақталатын процедура CALL арқылы орындалады және параметрлері болуы мүмкін. Сақталатын функция мән қайтарады және өрнекте қолданылады. Мысал MySQL-ге арналған."
  ],
  "Чем CALL отличается от вызова функции в SELECT?": [
    "How does CALL differ from calling a function in SELECT?",
    "CALL мен SELECT ішінде функцияны шақырудың айырмашылығы қандай?"
  ],
  "Триггер автоматически срабатывает при INSERT, UPDATE или DELETE. BEFORE выполняется до операции, AFTER после. NEW содержит новые значения, OLD — прежние (в зависимости от события).": [
    "A trigger fires automatically on INSERT, UPDATE or DELETE. BEFORE runs before the operation, AFTER after it. NEW contains new values, OLD previous values, depending on the event.",
    "Триггер INSERT, UPDATE немесе DELETE кезінде автоматты түрде іске қосылады. BEFORE операцияға дейін, AFTER кейін орындалады. Оқиғаға байланысты NEW жаңа, OLD бұрынғы мәндерді қамтиды."
  ],
  "Когда срабатывает BEFORE INSERT?": [
    "When does BEFORE INSERT fire?",
    "BEFORE INSERT қашан іске қосылады?"
  ],
  "Транзакция объединяет операции в одну логическую единицу. COMMIT подтверждает изменения, ROLLBACK отменяет неподтверждённые изменения транзакционных таблиц. В MySQL для этого обычно используется InnoDB.": [
    "A transaction combines operations into one logical unit. COMMIT confirms changes; ROLLBACK undoes uncommitted changes in transactional tables. MySQL commonly uses InnoDB for this.",
    "Транзакция операцияларды бір логикалық бірлікке біріктіреді. COMMIT өзгерістерді бекітеді, ROLLBACK транзакциялық кестелердегі бекітілмеген өзгерістерді кері қайтарады. MySQL-де бұл үшін әдетте InnoDB пайдаланылады."
  ],
  "Что произойдёт после ROLLBACK?": [
    "What happens after ROLLBACK?",
    "ROLLBACK орындалғаннан кейін не болады?"
  ],
  "Индекс помогает находить строки без полного просмотра таблицы. Он ускоряет некоторые запросы, но требует памяти и обслуживания при изменениях. EXPLAIN показывает план выполнения.": [
    "An index helps find rows without scanning the whole table. It speeds up some queries but requires storage and maintenance on changes. EXPLAIN shows the execution plan.",
    "Индекс бүкіл кестені қарап шықпай жолдарды табуға көмектеседі. Ол кейбір сұраныстарды жылдамдатады, бірақ сақтау орнын және өзгерістер кезінде қызмет көрсетуді қажет етеді. EXPLAIN орындалу жоспарын көрсетеді."
  ],
  "Почему не стоит индексировать каждый столбец?": [
    "Why should you avoid indexing every column?",
    "Неге әрбір бағанға индекс құруға болмайды?"
  ],
  "Недопустимый символ или конструкция в учебном запросе.": [
    "Unsupported character or construct in the learning query.",
    "Оқу сұранысында рұқсат етілмеген таңба немесе құрылым бар."
  ],
  "Недопустимый символ в запросе.": [
    "Unsupported character in the query.",
    "Сұраныста рұқсат етілмеген таңба бар."
  ],
  "Запрос не соответствует учебной конструкции. Проверьте условие и подсказку. Допустимы только команды этого задания.": [
    "The query does not match the learning construct. Check the instructions and hint. Only commands for this task are allowed.",
    "Сұраныс оқу құрылымына сәйкес емес. Шарт пен кеңесті тексеріңіз. Тек осы тапсырманың командаларына рұқсат етіледі."
  ],
  "Учебная среда занята. Повторите попытку.": [
    "Learning environment is busy. Try again.",
    "Оқу ортасы бос емес. Қайта көріңіз."
  ],
  "Локальная модель не включена. Установите LOCAL_LLM_ENABLED=1.": [
    "Local model is disabled. Set LOCAL_LLM_ENABLED=1.",
    "Жергілікті модель өшірулі. LOCAL_LLM_ENABLED=1 орнатыңыз."
  ],
  "Локальная модель не ответила корректно. Проверьте llama-server на порту 8080 или снимите галочку и используйте диагностику.": [
    "Local model did not respond correctly. Check llama-server on port 8080 or uncheck the option and use diagnostics.",
    "Жергілікті модель дұрыс жауап бермеді. 8080 портындағы llama-server қызметін тексеріңіз немесе белгіні алып, диагностиканы қолданыңыз."
  ]
};
let lang: Lang = 'ru';
try { const stored=localStorage.getItem('sql-mentor-language'); if(stored==='kk'||stored==='en')lang=stored; } catch {}
export function getLanguage(){return lang;}
export function setLanguage(next:Lang){lang=next;document.documentElement.lang=next;try{localStorage.setItem('sql-mentor-language',next)}catch{}}
export function t(value:any):any {if(typeof value!=='string')return value; if(value.trim()==='Учебная платформа · v2.0'&&lang==='ru')return 'Учебная платформа · v2.3';if(lang==='ru')return value;const key=value.trim(), row=Object.prototype.hasOwnProperty.call(dictionary,key)?dictionary[key]:undefined;if(!row)return value;return value.replace(key,row[lang==='en'?0:1]);}
export function diagnostic(value:any){if(typeof value!=='string'||lang==='ru')return value;let rest=value, parts:string[]=[];const keys=Object.keys(dictionary).filter(k=>k.length>2).sort((a,b)=>b.length-a.length);while(rest.trim()){rest=rest.trimStart();const key=keys.find(k=>rest.startsWith(k));if(!key){parts.push(rest);break;}parts.push(t(key));rest=rest.slice(key.length);}return parts.join(' ');}
